"""Verify the middle-rank matching obstruction and the incidence-only Fano example."""
from collections import Counter
from itertools import combinations, product
from earlier import square
import json


def ending(a,b):
    dp=[[0]*(len(b)+1) for _ in range(len(a)+1)]
    out={}
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            if x==y:
                dp[i+1][j+1]=dp[i][j]+1;out[i,j]=dp[i+1][j+1]
            else:dp[i+1][j+1]=max(dp[i][j+1],dp[i+1][j])
    return dp[-1][-1],out


def fixed_ranks(a,b,chars):
    best,fwd=ending(a,b);_,back=ending(a[::-1],b[::-1]);assert best==4
    runs={c:set() for c in chars};count=0
    for (i,j),p in fwd.items():
        if a[i] in runs:
            q=back[len(a)-1-i,len(b)-1-j]
            assert p+q==5
            runs[a[i]].add(p);count+=1
    return runs,count


def mixed_corners():
    high=tuple(range(7,11));checks=0
    for full in product(range(3),repeat=4):
        rows=[]
        for i,base in enumerate(square(0)):
            symbols=high if i<2 else high[::-1]
            seq=[c for c in symbols for _ in range(4 if full[c-7]==i else 1)]
            seqs=[];inserted=False
            for c in base:
                if c:seqs.append(c)
                elif not inserted:seqs+=seq;inserted=True
            rows.append(seqs)
        for u,v in combinations(range(3),2):
            ranks,matches=fixed_ranks(rows[u],rows[v],high);checks+=matches
            if (u,v)==(0,1):assert ranks=={c:{c-6} for c in high}
            else:assert all(g in ({1},{4}) for g in ranks.values())
    positive=square(0)
    for long in (0,1):
        ranks,matches=fixed_ranks(positive[2],positive[long],(0,6));checks+=matches
        assert {next(iter(z)) for z in ranks.values()}=={1,4}
    return checks


def incidence():
    # Difference set {0,1,3} in Z/7: every point pair is on exactly one line.
    lines=[{i,(i+1)%7,(i+3)%7} for i in range(7)]
    assert all(sum(x in L and y in L for L in lines)==1 for x,y in combinations(range(7),2))
    flags={(0,1+x,8+y) for y,L in enumerate(lines) for x in L}
    positive=[];deg=Counter();high=[]
    for f,g in combinations(sorted(flags),2):
        common=set(f)&set(g)
        if len(common)!=2:continue
        strong=(set(f)|set(g))-common
        high.append((common,strong));deg[f]+=1;deg[g]+=1
        positive.extend(tuple(sorted({v}|strong)) for v in common)
    assert len(high)==42 and len(flags)==21 and set(deg.values())=={4}
    assert len(positive)==len(set(positive))==84 and not flags.intersection(positive)
    return dict(rows=15,low_faces=len(flags),positive_faces=len(positive),high_columns=len(high),
                odd_loss_if_simultaneous=len(high)//2)


if __name__=='__main__':print(json.dumps(dict(local_orientations=81,forced_rank_matches=mixed_corners(),
                                        incidence=incidence())))
