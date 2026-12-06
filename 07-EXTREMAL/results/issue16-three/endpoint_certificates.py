"""Replay one decisive certificate per remaining nine-letter profile."""
import argparse
import gzip
import hashlib
import json
from pathlib import Path
import shutil

from check_shards import inventory
from experiment import solve
from q9_search import check_result, check_words, profile, records
from q9_witness import WORDS
from refine import cut_decisions, new_targets, slack


HERE = Path(__file__).resolve().parent


def targets(stage, cuts, head):
    decisions = cut_decisions(stage, cuts, head)
    pending = [s for s in new_targets(stage) if decisions[s] != "UNSAT"]
    pending.sort(key=lambda s: slack(profile(s)))
    assert len(decisions) == 36
    assert pending == (HERE/"sat-targets.txt").read_text().splitlines()
    index = json.loads((HERE/"evidence/word-sat-index.json").read_text())
    assert (index["head"], index["run"], index["conclusion"]) == (
        "d93e3a7f7448309d6205ea9022baea0870bdc6d3", 47669834881, "success")
    cases = {}
    assert [j["task"] for j in index["jobs"]] == list(range(12))
    for job in index["jobs"]:
        for case in job["cases"]:
            i = case["target"]
            assert i % 12 == job["task"] and i not in cases
            s = pending[i]
            assert case["slack"] == slack(profile(s))
            modes = case["modes"]
            assert 1 <= len(modes) <= 3 and modes[-1] in ("SAT", "UNSAT")
            cases[i] = (s, ("packing", "word", "combined")[len(modes)-1], modes[-1])
    assert set(cases) == set(range(len(pending))) and len(pending) == 31
    return cases


def original_sha(path):
    with gzip.open(path, "rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def replay(args):
    cases = targets(args.stage, args.cuts, args.head)
    assert 0 <= args.task < 12
    args.raw.mkdir(parents=True, exist_ok=True)
    for name in ("head.txt", "versions.txt"):
        shutil.copyfile(args.out/name, args.raw/name)
    with (args.out/"queries.jsonl").open("w") as ledger:
        for j, i in enumerate(range(args.task, len(cases), 12)):
            s, mode, expected = cases[i]
            cols = profile(s)
            catalog = args.cuts/f"cut-{slack(cols)}-{args.head}"/"cuts"
            folder = args.raw/f"{i}-{mode}"
            cert = solve(s, mode, 420, folder, args.bin, catalog)
            assert cert["status"] == expected
            assert original_sha(folder/"instance.cnf.gz") == cert["sha256"]
            result = dict(profile=s, status=expected)
            if expected == "UNSAT":
                assert cert["exit"] == 20 and cert["proof_exit"] == 0
                assert original_sha(folder/"solver.drat.gz") == cert["proof"]["sha256"]
                result.update(core=s, core_indices=list(range(len(cols))))
            else:
                assert mode != "packing" and cert["exit"] == 10
                check_words(cols, cert["words"])
                check_words(cols, WORDS)
                result["words"] = cert["words"]
            check_result(cols, result)
            row = dict(id=j, target=i, task=args.task, stage=mode, result=result,
                       certificate=cert, raw=f"word-proofs-{args.task}-{args.head}/{folder.name}")
            print(json.dumps(row, separators=(",", ":")), file=ledger, flush=True)
    print(json.dumps(dict(task=args.task, targets=list(range(args.task, len(cases), 12)))))


def combine(args):
    inventory(args.stage, args.head)
    cases = targets(args.stage, args.cuts, args.head)
    for s in range(5):
        src = args.cuts/f"cut-{s}-{args.head}"
        inventory(src, args.head)
        dst = args.out/f"cuts-{s}"
        dst.mkdir(parents=True)
        for name in ("head.txt", "SHA256SUMS", "packing.jsonl", "packing.command.txt",
                     "packing.exit.txt", "packing.stdout", "packing.stderr", "versions.txt"):
            shutil.copyfile(src/name, dst/("source-SHA256SUMS" if name=="SHA256SUMS" else name))
    for task in range(12):
        folder = args.current/f"core-{task}-{args.head}"
        inventory(folder, args.head)
        values = list(records(folder/"queries.jsonl"))
        assert [r["target"] for r in values] == list(range(task, len(cases), 12))
        for j, r in enumerate(values):
            s, mode, expected = cases[r["target"]]
            result, cert = r["result"], r["certificate"]
            assert (r["id"], r["task"], r["stage"]) == (j, task, mode)
            assert (cert["profile"], cert["mode"], cert["status"]) == (s, mode, expected)
            assert (result["profile"], result["status"]) == (s, expected)
            check_result(profile(s), result)
    print("All 5 rank-catalogue shards and 31 individual word or packing certificates verified.")


def check_summary(result_dir):
    summary = json.loads((result_dir/"summary.json").read_text())
    nine = summary["parameters"][1]
    assert nine["q"] == 9 and nine["rank_orbits"] == 1147
    assert nine["cores"] == {"SAT":1, "UNSAT":711}
    assert nine["orbits"] == {"SAT":1, "UNSAT":1146}
    assert all(x["orbits"].get("SAT", 0) >= 1 for x in summary["parameters"][1:])
    four = list(records(result_dir/"four.jsonl"))
    assert len(four) == 84 and all(x["status"] == "UNSAT" for x in four)
    print(json.dumps(dict(q9=nine, finite_endpoints=[x["q"] for x in summary["parameters"][1:]],
                          four_exclusions=len(four))))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("mode", choices=("replay", "combine", "check-summary"))
    for name in ("stage", "cuts", "current", "out", "raw", "bin"):
        p.add_argument("--"+name, type=Path)
    p.add_argument("--task", type=int)
    p.add_argument("--head")
    args = p.parse_args()
    if args.mode == "check-summary":
        check_summary(args.out)
    elif args.mode == "replay":
        replay(args)
    else:
        combine(args)
