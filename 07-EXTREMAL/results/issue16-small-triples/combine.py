"""Check all seven exclusions, their original compressed proof objects, and the four endpoints."""
import argparse
import gzip
import hashlib
import json
from pathlib import Path

from witnesses import WORDS, verify

HERE = Path(__file__).resolve().parent


def original_sha(path):
    with gzip.open(path,"rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()


def check_inventory(directory, head):
    assert (directory/"head.txt").read_text().strip() == head
    seen = set()
    for line in (directory/"SHA256SUMS").read_text().splitlines():
        digest, name = line.split(None,1)
        path = directory/name
        assert path.resolve().is_relative_to(directory.resolve()) and path not in seen
        seen.add(path)
        with path.open("rb") as f:
            assert hashlib.file_digest(f,"sha256").hexdigest() == digest
    assert seen == {p for p in directory.rglob("*") if p.is_file()}-{directory/"SHA256SUMS"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("head")
    parser.add_argument("prepare",type=Path)
    parser.add_argument("cases",type=Path)
    args = parser.parse_args()
    check_inventory(args.prepare,args.head)
    spectra = [json.loads(l) for l in (args.prepare/"spectra.stdout").read_text().splitlines()]
    assert [(r["q"],r["orbits"],r["unknown_cores"]) for r in spectra]==[(7,20,0),(10,84,7)]
    cases = (HERE/"q10-targets.txt").read_text().splitlines()
    assert len(cases)==len(set(cases))==7
    for i,p in enumerate(cases):
        src = args.cases/f"small-ten-{i}-{args.head}"
        check_inventory(src,args.head)
        rec = json.loads((src/"case/decision.json").read_text())
        assert (rec["index"],rec["profile"],rec["status"])==(i,p,"UNSAT")
        row = rec["runs"][-1]
        path=src/"case"/row["mode"]
        assert row["profile"]==p and row["exit"]==20 and row["proof_exit"]==0
        assert (path/"solver.exit.txt").read_text().strip()=="20"
        assert (path/"verify.exit.txt").read_text().strip()=="0"
        assert "s VERIFIED" in (path/"verify.stdout").read_text()
        assert original_sha(path/"instance.cnf.gz")==row["sha256"]
        assert original_sha(path/"solver.drat.gz")==row["proof"]["sha256"]
        print(json.dumps(dict(profile=p,mode=row["mode"],cnf=row["sha256"],drat=row["proof"]["sha256"])))
    for q in WORDS:
        print(json.dumps(verify(q,WORDS[q])))


if __name__=="__main__":
    main()
