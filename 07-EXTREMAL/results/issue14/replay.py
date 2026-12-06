"""Hosted replay. Keep the exact bytes, argv, numeric exits and SHA for each step."""
import argparse
import hashlib
import json
from pathlib import Path
import platform
import shutil
import subprocess
import sys
import tempfile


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
    # Inputs derived during a replay belong only to this invocation.
    scratch_dir = tempfile.TemporaryDirectory(prefix="issue14-", dir=out.parent)
    scratch = Path(scratch_dir.name)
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
        exe = scratch / "issue14-rank"
        run("compiler", ["g++", "--version"])
        run("build", ["g++", "-std=c++17", "-O3", "-Wall", "-Wextra", HERE/"m4_rank.cpp", "-o", exe])
        for profile in ("441","432","333","442","433","443","444"):
            log = run("ranks-" + profile, [exe, profile])
            record = json.loads(log.read_bytes())
            sizes = sorted(record["index_sizes"])
            assert record["type"]==profile and record["minimum"]==sizes[0]*sizes[1]
            assert record["minimum"]>=record["weight_target"]
        run("realize", [sys.executable, "-B", HERE/"rank_realization.py", "--all-pairs",
                        *sorted(out.glob("ranks-*.stdout"))])
    elif args.suite.startswith("boards"):
        shard = int(args.suite[-1])
        exe = scratch / "q19-board"
        masks = scratch / "q19-masks.txt"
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
        tables = scratch/"q19-tables"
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
        joined = run("join", [sys.executable,"-B",HERE/"q19_boards.py","join",tables])
        compiler = scratch/"q19-trace"
        masks = scratch/"q19-trace-masks.txt"
        work = scratch/"q19-traces"
        bounded = [sys.executable,"-B",HERE/"target19_batch.py"]
        run("compiler", ["g++","--version"])
        run("build-tracer", ["g++","-std=c++17","-O3",HERE/"q19_board.cpp","-o",compiler])
        run("mask-table", [sys.executable,"-B",HERE/"q19_boards.py","emit",masks])
        run("recover-profiles", [*bounded,"prepare","--board",compiler,"--masks",masks,
                                 "--join",joined,"--out",work])
        shutil.copyfile(work/"samples.json", out/"samples.json")
        trace_log = json.loads((work/"traces"/"commands.json").read_bytes())
        for step in trace_log:
            streams = {}
            for name,h in step["sha256"].items():
                dest = out/("trace-"+name)
                shutil.copyfile(work/"traces"/name,dest)
                assert digest(dest)==h
                streams[dest.name]=h
            receipt["steps"].append(dict(argv=step["argv"],exit=step["exit"],sha256=streams))
        run("sat-version", [sys.executable,"-m","pip","show","python-sat"])
        run("bounded-search", [*bounded,"solve","--samples",out/"samples.json","--out",out,
                               "--conflicts",20000,"--face-conflicts",4000])
        run("single-decompositions", [sys.executable,"-B",HERE/"single_decompositions.py",source])
        run("double-full-faces", [sys.executable,"-B",HERE/"double_full_faces.py",source,out])
        envelopes = scratch/"q19-envelopes"
        evaluator = scratch/"q19-envelope-batch"
        rules = scratch/"envelopes.txt"
        run("compile-envelopes", ["g++","-std=c++17","-O3",HERE/"q19_envelope.cpp","-o",envelopes])
        run("compile-batch", ["g++","-std=c++17","-O3",HERE/"q19_env_batch.cpp","-o",evaluator])
        run("envelopes", [envelopes,"emit",rules])
        run("actual-word-controls", [sys.executable,"-B",HERE/"verify_true_envelopes.py",
                                     HERE.parent/"structure/m3-q9.json","--batch",evaluator,"--rules",rules])
        batch = [sys.executable,"-B",HERE/"q19_batch.py"]
        configs = [out/f"double_mixed_{i}.json" for i in range(2)]
        tests = run("weak-face-inputs", [*batch,"emit",*configs])
        solved = run("weak-face-envelopes", [evaluator,rules,tests])
        results = run("cross-face-results", [*batch,"join",*configs,solved])
        summary = json.loads(results.read_bytes())
        assert [(r["local"],r["local_pass"],r["joined"],r["joined_pass"]) for r in summary] == [
            (1944,40,5688,0), (864,0,1152,0)]
    else:
        run("residues", [sys.executable, "-B", HERE/"residues.py"])
        run("local-audit", [sys.executable, "-B", HERE/"local_audit.py"])
        run("examples", [sys.executable, "-B", HERE/"examples.py", out])
        run("consequences", [sys.executable, "-B", HERE/"consequences.py", out])
        run("q19-obstruction", [sys.executable, "-B", HERE/"issue14_k4_obstruction.py"])
        run("high-layouts", [sys.executable, "-B", HERE/"high_layouts.py"])
        for script in ("single_full_faces","single_weak","single_anchor"):
            run(script, [sys.executable,"-B",HERE/(script+".py")])
        run("book-local", [sys.executable, "-B", HERE/"book.py"])
        run("book-76", [sys.executable, "-B", HERE/"build_book.py", "18"])
    receipt["certificates_sha256"] = {p.name:digest(p) for p in sorted(out.glob("*.json"))
                                      if p.name != "receipt.json"}
    save()
    scratch_dir.cleanup()


if __name__ == "__main__":
    main()
