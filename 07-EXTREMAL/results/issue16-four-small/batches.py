"""Test all four-word spectra for (5,16) and (6,19) in groups after subset obstructions."""
from collections import Counter
from itertools import combinations
import argparse
import json
from pathlib import Path

from four_orders import split_columns
from profile_batch import solve

PARTS=20


def projected_bound(cols):
    for size,maximum in ((2,6),(3,10),(4,12),(5,16)):
        if size>=len(cols):
            continue
        for ids in combinations(range(len(cols)),size):
            if all(sum(cols[j][r] for j in ids)>maximum for r in range(4)):
                return [size,maximum,ids]
    return None


def inventory(inputs,head):
    groups=[]
    stats={}
    for q,n,width in ((5,16,36),(6,19,96)):
        folder=inputs/f"four-spectra-{q}-{n}-{head}"
        assert (folder/"head.txt").read_text().strip()==head
        all_lines=(folder/"targets.txt").read_text().splitlines()
        assert all_lines==sorted(set(all_lines))
        assert len(all_lines)=={5:2067,6:18205}[q]
        survivors=[]
        cuts=Counter()
        for line in all_lines:
            cert=projected_bound(split_columns(line))
            if cert:
                cuts[cert[0]]+=1
            else:
                survivors.append(line)
        groups.extend((q,n,i//width,survivors[i:i+width]) for i in range(0,len(survivors),width))
        stats[q]=dict(n=n,before=len(all_lines),after=len(survivors),cuts=cuts)
    return groups,stats


def smoke(binaries,out):
    good="3342 3324"
    bad="4444 4444"
    alternatives="3444 4344"
    for i,(profiles,expected) in enumerate([([good],"SAT"),([bad,alternatives],"UNSAT"),([good,bad],"SAT")]):
        r=solve(profiles,binaries,out/f"fixture-{i}",30)
        assert r["status"]==expected
        print("fixture",i,expected,r["exit"])


if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--part",type=int,choices=range(PARTS))
    ap.add_argument("--head")
    ap.add_argument("--inputs",type=Path)
    ap.add_argument("--bin",type=Path,required=True)
    ap.add_argument("--out",type=Path,required=True)
    ap.add_argument("--smoke",action="store_true")
    args=ap.parse_args()
    if args.smoke:
        smoke(args.bin,args.out)
    else:
        groups,stats=inventory(args.inputs,args.head)
        print(json.dumps(stats),flush=True)
        args.out.mkdir(parents=True,exist_ok=True)
        with (args.out/"decisions.jsonl").open("w") as f:
            for j in range(args.part,len(groups),PARTS):
                q,n,i,lines=groups[j]
                r=solve(lines,args.bin,args.out/f"group-{j}",120)
                print(json.dumps(dict(q=q,n=n,group=j,local=i,**r),separators=(",",":")),file=f,flush=True)
                print(q,n,j,len(lines),r["status"],flush=True)
