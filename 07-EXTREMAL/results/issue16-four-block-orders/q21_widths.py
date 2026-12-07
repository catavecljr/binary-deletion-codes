"""Enumerate necessary width and multiplicity conditions on the four short blocks."""
from collections import Counter
from functools import lru_cache
from itertools import combinations,permutations,product
import json

def capacity(letters):
    return sum(min(h,letters) for h in (7,5,3,1))

def height(chosen):
    lengths={}
    longest=0
    for i,j in sorted(chosen):
        value=1+max((v for (a,b),v in lengths.items() if a<=i and b<=j),default=0)
        lengths[i,j]=value
        longest=max(longest,value)
    return longest

@lru_cache(None)
def stage_capacity(width,own,left,right):
    cells={(i,j) for i,j in product(range(1,5),repeat=2) if any(
        i>min(left,r) and j>min(right,own-r) for r in range(own+1))}
    # If a first local private letter has both ranks <= those of the
    # second, its alphabet label must be strictly smaller.
    for missing in range(len(cells)+1):
        for remove in combinations(cells,missing):
            if height(cells.difference(remove))<=width:
                return len(cells)-missing+own

def cover(q,n):
    total=q-1
    widths=0
    survivors=[]
    rank_survivors=[]
    for short in permutations(range(4)):
        if any(i==j for i,j in enumerate(short)):
            continue
        own=[short.index(i) for i in range(4)]
        for a in range(total+1):
            for b in range(total+1-a):
                for c in range(total+1-a-b):
                    w=(a,b,c,total-a-b-c)
                    need=[n-4*(total-w[i]-w[d]) for i,d in enumerate(own)]
                    if any(t>capacity(w[d])+4 for d,t in zip(own,need)):
                        continue
                    widths+=1
                    for copies in product(range(1,5),repeat=4):
                        for i,d in enumerate(own):
                            lower=min(copies[j] for j in range(4) if j not in (d,i))
                            cap=capacity(w[d])+copies[i]
                            if w[d]:
                                cap=min(cap,capacity(w[d]+1)+max(0,copies[i]-lower))
                            if need[i]>cap:
                                break
                        else:
                            survivors.append(dict(short=short,width=w,copies=copies))
                            for i,d in enumerate(own):
                                if not w[d]:continue
                                p,r=[copies[j] for j in range(4) if j not in (d,i)]
                                if need[i]>stage_capacity(w[d],copies[i],p,r):
                                    break
                            else:
                                rank_survivors.append(survivors[-1])
    return dict(q=q,n=n,widths_after_private_capacity=widths,
                cases=len(survivors),by_width=sorted((list(k),v) for k,v in Counter(tuple(sorted(z['width'])) for z in survivors).items()),
                after_rank_cells=len(rank_survivors),rank_sample=rank_survivors[:1])

if __name__=="__main__":print(json.dumps(cover(21,56)))
