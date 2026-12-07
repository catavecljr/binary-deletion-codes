"""Bind all ten checked-head artifacts to their verified contents and GitHub digests."""
from hashlib import file_digest
import json
import os
from pathlib import Path
import subprocess

head = os.environ["GITHUB_SHA"]
run = int(os.environ["GITHUB_RUN_ID"])
frozen = json.loads(Path(__file__).with_name("originals.json").read_bytes())
tags = {"geometry", "85", "86"} | {"proof-" + i for i in frozen["cases"]}
listing = json.loads(subprocess.check_output(["gh", "api", f"repos/{os.environ['GITHUB_REPOSITORY']}/actions/runs/{run}/artifacts?per_page=100"]))
assert listing["total_count"] == len(tags) == len(listing["artifacts"])
results = {}
for a in listing["artifacts"]:
    assert a["workflow_run"]["head_sha"] == head and a["workflow_run"]["id"] == run and not a["expired"]
    tag = a["name"].removeprefix("critical135-").removesuffix("-" + head)
    assert a["name"] == f"critical135-{tag}-{head}" and tag in tags and tag not in results
    root = Path("inputs") / a["name"]
    checksums = {}
    for line in (root/"SHA256SUMS").read_text().splitlines():
        checksum, name = line.split(maxsplit=1)
        name = name.removeprefix("./")
        assert name not in checksums
        checksums[name] = checksum
        with (root/name).open("rb") as stream:
            assert file_digest(stream, "sha256").hexdigest() == checksum
    assert set(checksums) == {x.relative_to(root).as_posix() for x in root.rglob("*") if x.is_file()} - {"SHA256SUMS"}
    assert (root/"head.txt").read_text().strip() == head
    assert all(int((root/n).read_bytes()) == 0 for n in checksums if n.endswith(".exit.txt"))
    if tag.startswith("proof-"):
        report = json.loads((root/"physical.stdout").read_bytes())
        assert report["source"] == frozen["cases"][tag[6:]] and report["case"] == int(tag[6:])
        assert (root/"verdict.stdout").read_text().strip() == "s VERIFIED"
        report.update(checker_exit=0, status="UNSAT")
    elif tag == "geometry":
        report = json.loads((root/"totals.stdout").read_bytes())
        assert report == frozen["geometry"]["fields"]
    else:
        report = frozen["words"][int(tag)-85]["fields"]
        v = json.loads((root/"verify.stdout").read_bytes())
        assert (v["k"],v["q"],v["n"],v["histogram"]) == (135,report["q"],report["n"],[0,0,0,0,9045])
        assert (root/"hash.stdout").read_text().split()[0] == report["physical_words"]
    results[tag] = dict(id=a["id"], digest=a["digest"], bytes=a["size_in_bytes"], result=report)
assert set(results) == tags
Path("evidence/result.json").write_text(json.dumps(dict(head=head,run=run,results=results,uniform_from=2807051),sort_keys=True,indent=2)+"\n")
print(head, run, sorted(results))
