"""Decide one remaining ten-symbol equality spectrum and keep its proof or model."""
from pathlib import Path
import argparse
import json
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "issue16-three"))
from experiment import solve
from q9_search import check_words, profile


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("index", type=int, choices=range(7))
    p.add_argument("catalogue", type=Path)
    p.add_argument("binaries", type=Path)
    p.add_argument("out", type=Path)
    args = p.parse_args()
    target = (HERE / "q10-targets.txt").read_text().splitlines()[args.index]
    runs = []
    for mode, seconds in (("packing", 90), ("combined", 480), ("word", 240)):
        row = solve(target, mode, seconds, args.out / mode, args.binaries, args.catalogue)
        runs.append(row)
        print(mode, row["status"], row["exit"], flush=True)
        if row["status"] == "SAT":
            check_words(profile(target), row["words"])
        if row["status"] in ("SAT", "UNSAT"):
            break
    result = dict(index=args.index, profile=target, status=runs[-1]["status"], runs=runs)
    (args.out / "decision.json").write_text(json.dumps(result) + "\n", encoding="ascii")


if __name__ == "__main__":
    main()
