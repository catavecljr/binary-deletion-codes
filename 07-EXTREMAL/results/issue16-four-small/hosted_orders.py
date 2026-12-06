"""Replay fixed count spectra for four words. Every bounded result retains its scope."""
import argparse
import json
from pathlib import Path

from four_orders import solve

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("inputs",type=Path)
    p.add_argument("binaries",type=Path)
    p.add_argument("out",type=Path)
    p.add_argument("part",type=int,choices=range(12))
    args=p.parse_args()
    targets=[]
    for q,n,cap in ((4,13,200),(5,16,240),(6,20,160),(6,19,120)):
        matches=list(args.inputs.glob(f"four-spectra-{q}-{n}-*/targets.txt"))
        assert len(matches)==1
        spectra=matches[0].read_text().splitlines()
        assert sorted(set(spectra))==spectra
        print(json.dumps(dict(q=q,n=n,admissible=len(spectra),probed=min(cap,len(spectra)))),flush=True)
        targets.extend((q,n,i,s) for i,s in enumerate(spectra[:cap]))
    args.out.mkdir(parents=True,exist_ok=True)
    with (args.out/"decisions.jsonl").open("w") as out:
        for j in range(args.part,len(targets),12):
            q,n,i,s=targets[j]
            row=solve(s,args.binaries,args.out/f"{q}-{n}-{i}",60)
            if row["status"]=="SAT":
                assert all(len(w)==n for w in row["words"])
            print(json.dumps(dict(q=q,n=n,orbit=i,**row)),file=out,flush=True)
            print(q,n,i,row["status"],flush=True)

if __name__=="__main__":
    main()
