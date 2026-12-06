"""Try exact word order and necessary saturated packings on small, explicitly named cores."""
from pathlib import Path
import argparse
import json
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "issue16-three"))
from endpoint_cnf import rank_cost
from experiment import solve
from q9_search import check_words, profile

CASES = {
    "seven": (
        "244 333 344 344 444",
        "234 334 342 343 423 433 444",
        "244 244 333 424 424 442 442",
        "244 333 334 343 424 433 442",
        "333 333 333 333 344 434 443",
        "333 333 333 334 343 433 444",
        "333 334 334 343 343 433 433",
    ),
    "eight-face": (
        "144 144 424 424 424 424 434 443",
        "144 244 244 244 344 344 414 442",
        "144 244 424 424 424 424 434 442",
        "144 414 442 442 442 442 442 444",
        "144 414 442 442 442 442 443 443",
        "144 424 424 424 424 424 434 442",
    ),
    "twenty": ("144 244 244 344 344 444 412 421",),
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("family", choices=CASES)
    parser.add_argument("part", type=int)
    parser.add_argument("catalogue", type=Path)
    parser.add_argument("binaries", type=Path)
    parser.add_argument("out", type=Path)
    args = parser.parse_args()
    text = CASES[args.family][args.part]
    cols = profile(text)
    slack = 64-sum(map(rank_cost, cols))
    modes = [("packing", 120), ("combined", 240), ("word", 160)] if slack==0 and args.family=="eight-face" else [("word", 180)]
    rows = []
    for mode, seconds in modes:
        row = solve(text,mode,seconds,args.out/mode,args.binaries,args.catalogue)
        rows.append(row)
        print(mode,row["status"],row["exit"],flush=True)
        if row["status"] == "SAT":
            check_words(cols,row["words"])
            print("words",json.dumps(row["words"]),flush=True)
        if row["status"] in ("SAT", "UNSAT"):
            break
    result = dict(family=args.family,index=args.part,profile=text,status=rows[-1]["status"],runs=rows)
    (args.out/"decision.json").write_text(json.dumps(result)+"\n",encoding="ascii")


if __name__=="__main__":
    main()
