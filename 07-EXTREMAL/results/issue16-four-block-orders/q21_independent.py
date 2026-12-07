"""Use all twenty monotone paths and subsets of the required size to verify the cut."""
from functools import lru_cache
from itertools import combinations, permutations, product
from pathlib import Path
import json
import sys

cells=range(16)
paths=[]
for down in combinations(range(6),3):
    i=j=0
    path=1
    for step in range(6):
        if step in down:i+=1
        else:j+=1
        path|=1<<(4*i+j)
    paths.append(path)
assert len(set(paths))==20

@lru_cache(None)
def possible(width,own,p,r,need):
    private=need-own
    if private<=0:return True
    if private>min(16,4*width):return False
    allowed=set()
    for used in range(own+1):
        for a,b in product(range(min(used,p),4),range(min(own-used,r),4)):
            allowed.add(4*a+b)
    for selected in combinations(sorted(allowed),private):
        mask=sum(1<<v for v in selected)
        if all((mask & path).bit_count()<=width for path in paths):
            return True
    return False

def verify():
    # One sorted width list per orbit, then all distinct labelled assignments.
    # Sort two neighbouring copy counts by transposing the square of ranks.
    checked=0
    feasible=[]
    for a in range(6):
        for b in range(a,(20-a)//3+1):
            for c in range(b,(20-a-b)//2+1):
                for w in sorted(set(permutations((a,b,c,20-a-b-c)))):
                    for own in permutations(range(4)):
                        if any(i==d for i,d in enumerate(own)):continue
                        targets=[56-4*(20-w[i]-w[d]) for i,d in enumerate(own)]
                        if any(t>min(16,4*w[d])+4 for t,d in zip(targets,own)):continue
                        for counts in product(range(1,5),repeat=4):
                            checked+=1
                            for i,d in enumerate(own):
                                p,r=sorted(counts[j] for j in range(4) if j not in (i,d))
                                if w[d]==0:
                                    if targets[i]>counts[i]:break
                                elif not possible(w[d],counts[i],p,r,targets[i]):
                                    break
                            else:
                                feasible.append((w,own,counts))
    assert not feasible
    return dict(monotone_paths=len(paths),cases_after_coarse_bound=checked,remaining=len(feasible))

if __name__=="__main__":
    sys.path.insert(0,str(Path(sys.argv[1]).resolve()))
    from cross_letter import quartet
    out=verify()
    examples=[]
    for width,copies in enumerate((3,3,2,2,1,1),1):
        row=quartet(width,copies)
        assert row["n"]==8*width+sum(min(width+1,h) for h in (7,5,3,1))
        examples.append(row)
    print(json.dumps(dict(verification=out,witnesses=examples)))
