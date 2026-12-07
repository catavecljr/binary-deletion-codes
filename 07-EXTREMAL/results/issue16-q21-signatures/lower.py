"""Read four whole words, compare two LCS algorithms and test puncturing the archived seeds."""
import argparse
from bisect import bisect_left
from collections import Counter, defaultdict
from itertools import combinations
import json
from pathlib import Path

HERE=Path(__file__).resolve().parent


def prefix_lcs(a,b):
    row=[0]*(len(b)+1)
    for x in a:
        old=row.copy()
        for j,y in enumerate(b,1):
            row[j]=old[j-1]+1 if x==y else max(old[j],row[j-1])
    return row[-1]


def positions_lcs(a,b):
    places=defaultdict(list)
    for j,y in enumerate(b):places[y].append(j)
    tails=[]
    for x in a:
        for j in reversed(places[x]):
            k=bisect_left(tails,j)
            if k==len(tails):tails.append(j)
            else:tails[k]=j
    return len(tails)


def check(words,q,n):
    assert len(words)==4 and all(len(w)==n for w in words)
    alphabet=sorted(set().union(*map(set,words)))
    assert len(alphabet)==q
    maxima=[max(Counter(w).values()) for w in words]
    assert max(maxima)<=4
    pairs=[(prefix_lcs(s,t),positions_lcs(s,t)) for s,t in combinations(words,2)]
    assert all(a==b<=4 for a,b in pairs)
    return dict(q=q,n=n,alphabet=''.join(alphabet),words=words,maximum_multiplicities=maxima,
                prefix_dp=[a for a,b in pairs],positions_lis=[b for a,b in pairs])


def puncture(rows,target=56):
    labels=sorted(set().union(*map(set,rows)))
    losses={c:tuple(w.count(c) for w in rows) for c in labels}
    labels.sort(key=lambda c:(sum(losses[c]),c))
    costs=[sum(losses[c]) for c in labels]
    cap=[len(w)-target for w in rows]
    visited=0
    def visit(start,left,budget,removed):
        nonlocal visited
        visited+=1
        if left==0:
            words=[''.join(c for c in w if c not in removed)[:target] for w in rows]
            return {'removed':removed,'result':check(words,21,target)}
        if len(labels)-start<left or sum(costs[start:start+left])>sum(budget):return None
        for i in range(start,len(labels)-left+1):
            label=labels[i]
            room=[x-y for x,y in zip(budget,losses[label])]
            if min(room)>=0:
                hit=visit(i+1,left-1,room,removed+label)
                if hit:return hit
        return None
    result=visit(0,len(labels)-21,cap,'')
    return dict(q=len(labels),n=len(rows[0]),visited=visited,witness=result)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--candidate',type=Path)
    a=p.parse_args()
    seeds=json.loads((HERE/'lower-seeds.json').read_bytes())
    if a.candidate:
        data=json.loads(a.candidate.read_bytes());print(json.dumps(check(data['words'],21,56)));raise SystemExit
    for q,words in seeds.items():
        valid=check(words,int(q),len(words[0]))
        if q=='21':print(json.dumps(valid,sort_keys=True))
        else:print(json.dumps(puncture(words),sort_keys=True))
