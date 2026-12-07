"""Enumerate all one-high oriented face-frequency tables in the specified subfamily."""
from collections import Counter
from functools import lru_cache
from itertools import combinations_with_replacement,permutations,product
from math import prod
from pathlib import Path
import argparse
import json
import sys

def enumerate_families(results,kernels,manifest):
    sys.path.insert(0,str(results/"issue16-four-remaining/h6-next"))
    from match import columns,Target,check_injection
    small=[(p,columns(p)) for p in json.loads(kernels.read_bytes()) if len(p.split()[0])==3]
    ranks={}
    @lru_cache(None)
    def local(width,c,a,b):
        high=(c,a,b)
        vals=sorted(high)
        rank=vals[0]*vals[1] if sum(vals)>8 else vals[1]+2*vals[0]-2
        keep=[]
        for private in combinations_with_replacement(range(1,5),width):
            if not 16-c<=sum(private)<=(64-rank)//4:continue
            big=(high,)+tuple((r,4,4) for r in private)
            target=Target(big)
            for p,sub in small:
                fit=target.embedding(sub)
                if fit:
                    check_injection(sub,big,*fit)
                    ranks.setdefault((width,c,a,b),[]).append(dict(private=private,small=p,rows=fit[0],labels=fit[1]))
                    break
            else:keep.append(private)
        return keep
    seen_count=Counter()
    widths_count=Counter()
    with manifest.open("w",encoding="utf8") as out:
        for own in ((1,0,3,2),(1,2,3,0)):
            group=[p for p in permutations(range(4)) if all(own[p[i]]==p[own[i]] for i in range(4))]
            for w in product(range(11),repeat=4):
                if sum(w)!=20 or any(w[i]+w[d]!=10 for i,d in enumerate(own)):continue
                for c in product(range(1,5),repeat=4):
                    orbit={(tuple(w[i] for i in p),tuple(c[i] for i in p)) for p in group}
                    if (w,c)!=min(orbit):continue
                    seen_count["directed_width_and_copy_orbits"]+=1
                    profiles=[]
                    for i,d in enumerate(own):
                        a,b=sorted(c[j] for j in range(4) if j not in (d,i))
                        ops=local(w[d],c[i],a,b)
                        if not ops:break
                        profiles.append(ops)
                    else:
                        count=prod(map(len,profiles))
                        seen_count["nonempty_orbits"]+=1
                        seen_count["table_choices_before_stabilizers"]+=count
                        widths_count[tuple(sorted(w))]+=count
                        print(json.dumps(dict(own=own,width=w,high=c,local=profiles,count=count)),file=out)
    exclusions=manifest.with_suffix(".injections.jsonl")
    with exclusions.open("w",encoding="utf8") as f:
        for state,items in sorted(ranks.items()):
            for row in items:print(json.dumps(dict(state=state,**row)),file=f)
    return dict(totals=seen_count,by_width=sorted((list(w),v) for w,v in widths_count.items()),
                local_states=local.cache_info().currsize,three_row_negatives=len(small))

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("results",type=Path)
    p.add_argument("kernels",type=Path)
    p.add_argument("output",type=Path)
    a=p.parse_args()
    print(json.dumps(enumerate_families(a.results,a.kernels,a.output)))
