"""Decide six-letter near-optimal faces and the seven-letter projections of a shared 2222."""
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"issue16-three"))
from experiment import solve

CASES=("144 222 244 244 344 344 444","222 244 244 244 244 344 444",
       "222 244 244 244 344 344 344","234 244 244 344 344 444","244 244 244 334 344 444")
if __name__=="__main__":
    i=int(sys.argv[1])
    row=solve(CASES[i],"word",240,Path("evidence/private-case"),Path("solver/bin"),Path("."))
    print(i,CASES[i],row["status"],row["exit"],row.get("words",[]),flush=True)
