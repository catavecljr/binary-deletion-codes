"""Reconstruct the quadratic slices and check every pair with DP and strict LIS."""
from bisect import bisect_left
from collections import Counter, defaultdict
from itertools import combinations, product
import json


def quadratic_slices(p,r):
    parts=defaultdict(list)
    for a,b,c in product(range(r),range(p),range(p)):
        label=(a*p+b)*p+c
        for u in range(p):
            key=(u,(a*u*u+b*u+c)%p)
            parts[key].append(((2*a*u+b)%p,a,label))
    return [[label for _,_,label in sorted(items) for _ in range(2)]
            for _,items in sorted(parts.items())]


def lcs_lis(a,b):
    positions=defaultdict(list)
    for i,x in enumerate(b):
        positions[x].append(i)
    tails=[]
    for x in a:
        for i in reversed(positions[x]):
            j=bisect_left(tails,i)
            if j==len(tails):
                tails.append(i)
            else:
                tails[j]=i
    return len(tails)


def lcs_dp(a,b):
    # Only common symbols can occur in a common subsequence.
    ca,cb=set(a),set(b)
    u=[x for x in a if x in cb]
    v=[x for x in b if x in ca]
    old=[0]*(len(v)+1)
    for x in u:
        cur=[0]
        for j,y in enumerate(v):
            cur.append(old[j]+1 if x==y else max(old[j+1],cur[-1]))
        old=cur
    return old[-1]


def verify(p,r):
    rows=quadratic_slices(p,r)
    assert len(rows)==p*p and len(set(x for row in rows for x in row))==r*p*p
    assert all(len(a)==2*r*p and set(Counter(a).values())=={2} for a in rows)
    hist=Counter()
    for a,b in combinations(rows,2):
        v=lcs_lis(a,b)
        assert v==lcs_dp(a,b) and v<=4
        hist[v]+=1
    return dict(p=p,r=r,k=len(rows),q=r*p*p,n=2*r*p,lcs=dict(sorted(hist.items())))


if __name__=='__main__':
    print(json.dumps([verify(p,r) for p,r in ((3,1),(3,3),(5,2),(5,5),(7,7),(11,3),(11,11))]))
