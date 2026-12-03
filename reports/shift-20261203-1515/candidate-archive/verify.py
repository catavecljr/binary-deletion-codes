"""Verify a candidate distribution against Git, GitHub Actions and six independent artifact ZIPs."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import tarfile
from zipfile import ZipFile

REPO = "catavecljr/binary-deletion-codes"
RECEIPTS = ["candidate-" + name for name in ("BD01", "BD02", "BD03", "BD04", "BD05", "materials")]


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def gh(path):
    return subprocess.check_output(["gh", "api", f"repos/{REPO}/{path}"])


def digest(data):
    return hashlib.sha256(data).hexdigest()


def manifest(raw):
    entries = {}
    for line in raw.decode().splitlines():
        h, name = line.split("  ", 1)
        name = name.removeprefix("./")
        require(re.fullmatch("[a-f0-9]{64}", h) and name not in entries, line)
        entries[name] = h
    return entries


def artifact(directory, metadata, run, sha, download):
    name = metadata["name"]
    source = metadata["workflow_run"]
    require(source["head_sha"] == sha and source["id"] == run, f"{name}: wrong workflow")
    path = directory / (name + ".zip")
    if download and not path.exists():
        directory.mkdir(parents=True, exist_ok=True)
        path.write_bytes(gh(f"actions/artifacts/{metadata['id']}/zip"))
    with path.open("rb") as f:
        actual = hashlib.file_digest(f, "sha256").hexdigest()
    require("sha256:" + actual == metadata["digest"] and path.stat().st_size == metadata["size_in_bytes"],
            f"{name}: ZIP digest or size mismatch")
    print(f"{name} artifact={metadata['id']} zip_sha256={actual}")
    return path


def git_index(sha):
    raw = subprocess.check_output(["git", "ls-tree", "-rz", sha])
    entries = {}
    for item in raw.rstrip(b"\0").split(b"\0"):
        info, path = item.split(b"\t", 1)
        mode, kind, oid = info.split()
        require(kind == b"blob" and mode in (b"100644", b"100755"), repr(path))
        entries[path.decode()] = (oid.decode(), mode == b"100755")
    return entries


def verify(sha, run, directory, download):
    require(re.fullmatch("[0-9a-f]{40}", sha), "Expected the full commit ID")
    info = json.loads(gh(f"actions/runs/{run}"))
    require(info["head_sha"] == sha and info["conclusion"] == "success", "Run identity or status")
    items = json.loads(gh(f"actions/runs/{run}/artifacts?per_page=100"))["artifacts"]
    dist = "reviewed-inputs-" + sha
    selected = {a["name"]: a for a in items if a["name"] in [dist, *RECEIPTS]}
    require(len(selected) == 7, "Expected the distribution and all six receipts")
    print(f"run={run} attempt={info['run_attempt']} candidate={sha}")
    zipped = artifact(directory, selected[dist], run, sha, download)
    archive_name = f"candidate-{sha}.tar.gz"
    archive = directory / archive_name
    with ZipFile(zipped) as z:
        require(sorted(z.namelist()) == sorted([archive_name, "SHA256SUMS"]), "Distribution ZIP members")
        data = z.read(archive_name)
        expected = z.read("SHA256SUMS")
        require(manifest(expected) == {archive_name: digest(data)}, "Distribution SHA256SUMS")
        print(f"archive_bytes={len(data)} archive_sha256={digest(data)}")
        if download and not archive.exists():
            archive.write_bytes(data)
        with archive.open("rb") as f:
            require(hashlib.file_digest(f, "sha256").hexdigest() == digest(data), "Downloaded tarball changed")
        del data

    expected_evidence = {}
    for name in RECEIPTS:
        path = artifact(directory / "receipts", selected[name], run, sha, download)
        with ZipFile(path) as z:
            files = [i.filename for i in z.infolist() if not i.is_dir()]
            require(len(set(files)) == len(files) and z.read("head.txt").decode().strip() == sha, name)
            hashes = {n: digest(z.read(n)) for n in files}
            listed = manifest(z.read("SHA256SUMS"))
            require(listed == {n: h for n, h in hashes.items() if n != "SHA256SUMS"}, name + " manifest")
            expected_evidence.update({f"evidence/{name}/{n}": h for n, h in hashes.items()})

    files, sources = {}, {}
    internal = None
    with tarfile.open(archive, "r|gz") as tar:
        for m in tar:
            if m.isdir():
                continue
            require(m.isfile() and m.name not in files, f"Unexpected tar entry {m.name}")
            raw = tar.extractfile(m).read()
            files[m.name] = digest(raw)
            if m.name == "FILES.sha256":
                internal = manifest(raw)
            elif m.name.startswith("source/"):
                blob = hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest()
                sources[m.name.removeprefix("source/")] = (blob, bool(m.mode & 0o111))
            elif m.name == "CANDIDATE_COMMIT":
                require(raw.decode().strip() == sha, "Archived commit marker")
    require(internal == {n: h for n, h in files.items() if n != "FILES.sha256"}, "Internal FILES.sha256")
    require(sources == git_index(sha), "Archived source blobs or executable bits differ from the Git tree")
    top = {n for n in files if not n.startswith(("source/", "evidence/"))}
    require(top == {"CANDIDATE_COMMIT", "FILES.sha256", "REPRODUCE.md"}, "Unexpected top-level members")
    require({n:h for n,h in files.items() if n.startswith("evidence/")} == expected_evidence, "Receipt payloads")
    require(files["REPRODUCE.md"] == files["source/reports/shift-20261203-1515/REPRODUCE.md"], "Reproduction guide")
    paper = "evidence/candidate-materials/manuscript"
    require(files[paper + ".md"] == files["source/paper/manuscript.md"], "Paper source")
    print(f"manifest_files={len(internal)} git_blobs_and_modes={len(sources)} "
          f"receipt_files={len(expected_evidence)} matching_receipt_heads={len(RECEIPTS)}")
    print(f"paper_pdf_sha256={files[paper + '.pdf']} internal_manifest_sha256={files['FILES.sha256']}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sha")
    parser.add_argument("run", type=int)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--download", action="store_true", help="download any missing ZIPs and distribution tarball")
    args = parser.parse_args()
    verify(args.sha, args.run, args.directory, args.download)
