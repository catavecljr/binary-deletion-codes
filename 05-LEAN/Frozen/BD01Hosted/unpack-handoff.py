"""Verify the pinned handoff archive and recover the original artifact layout."""

from hashlib import file_digest
from pathlib import Path
from shutil import copyfileobj
from tempfile import TemporaryFile
from zipfile import ZipFile
import json
import sys

OUTER = "bbe9e211f50aae191fc67f98e4f590b7b9b239cd9c1c21c90b857b5ebd050e59"
SHARD_RUN = "47391517971"
GRAPH_RUN = "47402545150"


def unpack(source, destination):
    expected = {
        (SHARD_RUN, f"bd01-objects-{i}"): {"objects.tar.zst"} for i in range(96)
    }
    expected[(SHARD_RUN, "bd01-prepared")] = {"prepared.tar.zst"}
    expected[(GRAPH_RUN, "bd01-recovered-graph")] = {
        "graph.tar.zst", "proof-head.txt", "recovery-head.txt",
    }
    with source.open("rb") as raw:
        checksum = file_digest(raw, "sha256").hexdigest()
    if checksum != OUTER:
        raise ValueError(f"unexpected handoff digest {checksum}")
    print(f"Verified outer ZIP sha256:{checksum}", flush=True)
    with ZipFile(source) as bundle:
        index = json.loads(bundle.read("index.json"))
        entries = [(run, item["name"]) for run, item in index]
        if len(entries) != len(expected) or set(entries) != expected.keys():
            raise ValueError("expected 96 shards, prepared inputs and recovered graph")
        for run, item in index:
            name = item["name"]
            output = destination / name
            output.mkdir(parents=True)
            with bundle.open(f"{run}/{name}.zip") as src, TemporaryFile() as tmp:
                copyfileobj(src, tmp)
                tmp.seek(0)
                digest = "sha256:" + file_digest(tmp, "sha256").hexdigest()
                if digest != item["digest"]:
                    raise ValueError(f"digest mismatch in {name}")
                with ZipFile(tmp) as archive:
                    files = archive.namelist()
                    if len(set(files)) != len(files) or set(files) != expected[run, name]:
                        raise ValueError(f"unexpected files in {name}: {files}")
                    archive.extractall(output)
            print(f"{run} {item['id']} {name} {digest}", flush=True)


if __name__ == "__main__":
    unpack(Path(sys.argv[1]), Path(sys.argv[2]))
