"""Hosted replay. Keep the exact bytes, argv, numeric exits and SHA for each step."""
import argparse
import hashlib
import json
from pathlib import Path
import platform
import subprocess
import sys


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("suite", choices=["ranks", "review"])
    parser.add_argument("out", type=Path)
    args = parser.parse_args()
    out = args.out.resolve()
    out.mkdir(parents=True, exist_ok=True)
    receipt = dict(sha=subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT,
                                               text=True).strip(), suite=args.suite,
                   cwd=str(ROOT), platform=platform.platform(), python=sys.version, steps=[])

    def save():
        (out / "receipt.json").write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")

    def run(label, cmd):
        cmd = list(map(str, cmd))
        log, err = (out / (label + suffix) for suffix in (".stdout", ".stderr"))
        with log.open("wb") as a, err.open("wb") as b:
            rc = subprocess.run(cmd, cwd=ROOT, stdout=a, stderr=b).returncode
        receipt["steps"].append(dict(argv=cmd, exit=rc, sha256={p.name:digest(p) for p in (log,err)}))
        save()
        print(label, "exit", rc, flush=True)
        if rc:
            print(err.read_text(errors="replace")[-2048:])
            raise SystemExit(rc)

    if args.suite == "ranks":
        exe = out.parent / "issue14-rank"
        run("compiler", ["g++", "--version"])
        run("build", ["g++", "-std=c++17", "-O3", "-Wall", "-Wextra", HERE/"m4_rank.cpp", "-o", exe])
        for profile in ("441","432","333","442","433","443","444"):
            run("ranks-" + profile, [exe, profile])
        run("realize", [sys.executable, "-B", HERE/"rank_realization.py", "--all-pairs",
                        *sorted(out.glob("ranks-*.stdout"))])
    else:
        run("residues", [sys.executable, "-B", HERE/"residues.py"])
        run("local-audit", [sys.executable, "-B", HERE/"local_audit.py"])
        run("examples", [sys.executable, "-B", HERE/"examples.py", out])
        run("q19-obstruction", [sys.executable, "-B", HERE/"issue14_k4_obstruction.py"])
        run("book-local", [sys.executable, "-B", HERE/"book.py"])
        run("book-76", [sys.executable, "-B", HERE/"build_book.py", "18"])
    receipt["certificates_sha256"] = {p.name:digest(p) for p in sorted(out.glob("*.json"))
                                      if p.name != "receipt.json"}
    save()


if __name__ == "__main__":
    main()
