"""Find common two-block decompositions allowed by rank volume."""
import argparse
from collections import Counter
from itertools import combinations
from pathlib import Path


def cost(c):
    x,y,z=sorted(c)
    return x*y if sum(c)>8 else y+2*x-2


def options(cols, mixed=True):
    weights=list(map(cost,cols))
    total=sum(weights)
    for a,b in combinations(range(3),2):
        shared=[min(v[a],v[b]) for v in cols]
        for left in (1,2):
            if max(shared)>4-left:
                continue
            # Each side must contain at least one dense letter.
            lo=max(1,total-16*(4-left))
            hi=min(total-1,16*left)
            indices=[i for i,v in enumerate(shared) if v<=left]
            choices=[indices]
            if mixed and left==1:
                z=3-a-b
                choices=[[i for i in indices if not(cols[i][r]==cols[i][z]==4)] for r in (a,b)]
            for ids in choices:
                possible=1
                for i in ids:
                    possible|=possible<<weights[i]
                if any(possible&(1<<j) for j in range(lo,hi+1)):
                    yield a,b,left,ids,lo,hi


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("inputs",type=Path,nargs="+")
    args=p.parse_args()
    for path in args.inputs:
        tally=Counter()
        for row in path.read_text().splitlines():
            cols=[tuple(map(int,c)) for c in row.split()]
            tally[(bool(list(options(cols,False))),bool(list(options(cols))))]+=1
        print(path.name,dict(tally))
