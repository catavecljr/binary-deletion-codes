"""Hosted replay. Keep the exact bytes, argv, numeric exits and SHA for each step."""
import argparse
import hashlib
import json
from pathlib import Path
import platform
import shutil
import subprocess
import sys


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("suite", choices=["ranks", "review", "join", *(f"boards{i}" for i in range(7))])
    parser.add_argument("out", type=Path)
    parser.add_argument("--inputs", type=Path)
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
        return log

    if args.suite == "ranks":
        exe = out.parent / "issue14-rank"
        run("compiler", ["g++", "--version"])
        run("build", ["g++", "-std=c++17", "-O3", "-Wall", "-Wextra", HERE/"m4_rank.cpp", "-o", exe])
        for profile in ("441","432","333","442","433","443","444"):
            run("ranks-" + profile, [exe, profile])
        run("realize", [sys.executable, "-B", HERE/"rank_realization.py", "--all-pairs",
                        *sorted(out.glob("ranks-*.stdout"))])
    elif args.suite.startswith("boards"):
        shard = int(args.suite[-1])
        exe = out.parent / ("q19-board-"+str(shard))
        masks = out.parent / ("q19-masks-"+str(shard)+".txt")
        board_script = [sys.executable, "-B", HERE/"q19_boards.py"]
        run("compiler", ["g++", "--version"])
        run("build", ["g++","-std=c++17","-O3",HERE/"q19_board.cpp","-o",exe])
        run("masks", [*board_script,"emit",masks])
        receipt["generated_mask_table"] = {"sha256":digest(masks),"bytes":masks.stat().st_size}
        cases = run("jobs", [*board_script,"jobs"]).read_text().splitlines()
        assert len(cases)==len(set(cases))==49
        for case in cases[shard::7]:
            run("case-"+case, [exe,masks,case])
    elif args.suite == "join":
        source = args.inputs
        if source is None:
            parser.error("join needs --inputs pointing to the seven extracted shards")
        tables = out.parent/"q19-tables"
        tables.mkdir(exist_ok=True)
        for i in range(7):
            folder = source / f"issue14-boards{i}-{receipt['sha']}"
            part = json.loads((folder/"receipt.json").read_bytes())
            assert part["sha"]==receipt["sha"] and part["suite"]==f"boards{i}"
            for step in part["steps"]:
                assert step["exit"]==0
                for name, h in step["sha256"].items():
                    assert digest(folder/name)==h
            for table in folder.glob("case-*.stdout"):
                dest = tables/(table.stem.removeprefix("case-")+".json")
                assert not dest.exists()
                shutil.copyfile(table,dest)
        assert len(list(tables.glob("*.json")))==49
        run("join", [sys.executable,"-B",HERE/"q19_boards.py","join",tables])
    else:
        run("residues", [sys.executable, "-B", HERE/"residues.py"])
        run("local-audit", [sys.executable, "-B", HERE/"local_audit.py"])
        run("examples", [sys.executable, "-B", HERE/"examples.py", out])
        run("q19-obstruction", [sys.executable, "-B", HERE/"issue14_k4_obstruction.py"])
        run("high-layouts", [sys.executable, "-B", HERE/"high_layouts.py"])
        run("book-local", [sys.executable, "-B", HERE/"book.py"])
        run("book-76", [sys.executable, "-B", HERE/"build_book.py", "18"])
    receipt["certificates_sha256"] = {p.name:digest(p) for p in sorted(out.glob("*.json"))
                                      if p.name != "receipt.json"}
    save()


if __name__ == "__main__":
    main()
