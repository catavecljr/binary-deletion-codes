"""Fetch the author's original files and check their Git blob IDs before use."""

import base64
import hashlib
import json
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.error import URLError
from urllib.request import Request, urlopen

REVISION = "885945f7f6747fca0e887d74fe1cde5ac23543b7"
REPO = "MLI-lab/DistributedFunSearch"
SOURCE = Path(__file__).resolve().parent / "source"
FILES = {
    "analysis/baselines/kamis/convert_lmdb_to_metis.py": "ca11e27632b55a8a1df44864c047538a88975721",
    "analysis/baselines/lower_bounds/gurobi_mis.py": "f494f6e87112d2ff2fb93231c97e72703779819d",
    "analysis/baselines/upper_bounds/upper_bound_LP.py": "ae551b873ad3bc61bc625c6eb59f47695cab9461",
    "analysis/utils/graph_paths.py": "099f64d225ad33daf0aae3f85ad8da4d1483ad4b",
    "src/graphs/construct_graphs/construct_graphs.py": "b44bd1f453ebbd4594df01d9ac199f56326c911f",
    "src/graphs/deletion/binary/s2/graph_d_s2_n8_q2.lmdb/data.mdb": "5b2c1bc1628351e6d5c5df5f9b356fee2806cf0b",
    "src/graphs/deletion/binary/s2/graph_d_s2_n8_q2.lmdb/lock.mdb": "946c667ed4890a5ce58609469b03a54ceca59f9e",
}


def read_url(url):
    with urlopen(Request(url, headers={"User-Agent": "binary-deletion-codes-replication"}), timeout=60) as response:
        return response.read()


def fetch_file(relative, expected):
    target = SOURCE / relative
    url = f"https://raw.githubusercontent.com/{REPO}/{REVISION}/{relative}"
    cached = target.is_file()
    if cached:
        data = target.read_bytes()
        origin = "cache"
    else:
        try:
            data = read_url(url)
            origin = "raw.githubusercontent.com"
        except (URLError, TimeoutError) as error:
            print(f"raw download failed: {error}; trying the GitHub blob API", flush=True)
            blob = json.loads(read_url(f"https://api.github.com/repos/{REPO}/git/blobs/{expected}"))
            if blob["encoding"] != "base64":
                raise ValueError("Unexpected GitHub blob encoding")
            data = base64.b64decode(blob["content"])
            origin = "api.github.com"
    ident = hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()
    if ident != expected:
        raise ValueError(f"Wrong Git blob for {relative}: {ident} != {expected}")
    if not cached:
        target.parent.mkdir(parents=True, exist_ok=True)
        with NamedTemporaryFile(dir=target.parent, delete=False) as tmp:
            tmp.write(data)
        Path(tmp.name).replace(target)
    print(f"{relative} bytes={len(data)} git_blob={ident} sha256={hashlib.sha256(data).hexdigest()} source={origin}",
          flush=True)


if __name__ == "__main__":
    print(f"revision={REVISION} repository=https://github.com/{REPO}", flush=True)
    for path, git_blob in FILES.items():
        fetch_file(path, git_blob)
