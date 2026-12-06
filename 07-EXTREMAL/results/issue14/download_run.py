"""Download a successful Issue 14 replay, validating GitHub ZIP and receipt hashes."""
import argparse
import hashlib
import io
import json
from pathlib import Path
import subprocess
import zipfile


REPO = "catavecljr/binary-deletion-codes"


def api(path):
    return subprocess.check_output(["gh","api",f"repos/{REPO}/actions/{path}"])


def main():
    p = argparse.ArgumentParser()
    p.add_argument("run", type=int)
    p.add_argument("directory", type=Path)
    args = p.parse_args()
    run = json.loads(api(f"runs/{args.run}"))
    if run["conclusion"] != "success":
        raise ValueError("Run has not succeeded")
    sha = run["head_sha"]
    target = args.directory / sha
    records = []
    for a in json.loads(api(f"runs/{args.run}/artifacts"))["artifacts"]:
        data = api(f"artifacts/{a['id']}/zip")
        checksum = hashlib.sha256(data).hexdigest()
        if a["digest"] != "sha256:"+checksum or a["size_in_bytes"] != len(data):
            raise ValueError("ZIP identity or size mismatch")
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            r = json.loads(z.read("receipt.json"))
            suite = r["suite"]
            if r["sha"] != sha or a["name"] != f"issue14-{suite}-{sha}":
                raise ValueError("Mismatched checkout")
            files = dict(r["certificates_sha256"])
            for step in r["steps"]:
                if step["exit"] != 0:
                    raise ValueError(step)
                files.update(step["sha256"])
            if set(z.namelist()) != set(files) | {"receipt.json"}:
                raise ValueError("Missing or unlisted member")
            for name,h in files.items():
                if Path(name).name != name or hashlib.sha256(z.read(name)).hexdigest()!=h:
                    raise ValueError("Unverified file "+name)
            dest = target/suite
            dest.mkdir(parents=True, exist_ok=True)
            for name in z.namelist():
                (dest/name).write_bytes(z.read(name))
        records.append(dict(suite=suite,run=args.run,sha=sha,id=a["id"],
                            url=f"https://github.com/{REPO}/actions/runs/{args.run}/artifacts/{a['id']}",
                            sha256=checksum,size=len(data),members=len(files)+1,successful_steps=len(r["steps"])))
    suites = {r["suite"] for r in records}
    expected = {"review","ranks"}
    if "join" in suites or any(s.startswith("boards") for s in suites):
        expected.update(["join", *(f"boards{i}" for i in range(7))])
    if suites != expected or len(records) != len(expected):
        raise ValueError("Incomplete suites")
    (target/"artifacts.json").write_bytes((json.dumps(records,indent=2)+"\n").encode())
    print(json.dumps(records))


if __name__=="__main__":
    main()
