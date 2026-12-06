"""Replay the seven additional rank-packing exclusions needed by the general onset bound."""
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
sys.path[:0]=[str(HERE.parent/"issue16-small-triples"),str(HERE.parent/"issue16-three")]
from probe import CASES
from experiment import solve

if __name__=="__main__":
    i=int(sys.argv[1])
    targets=[(HERE.parent/"issue16-small-triples/q10-targets.txt").read_text().splitlines()[-1],*CASES["eight-face"]]
    row=solve(targets[i],"packing",240,Path("evidence/case"),Path("solver/bin"),Path("cuts/cuts"))
    assert row["status"]=="UNSAT" and row["exit"]==20 and row["proof_exit"]==0
    print(i,targets[i],row["sha256"],row["proof"]["sha256"])
