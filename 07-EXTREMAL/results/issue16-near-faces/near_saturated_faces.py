"""Classify the projections of total multiplicity at least ten on a forced heavy face."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, permutations, product
import json
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
RESULTS=HERE.parent
sys.path[:0]=[str(RESULTS/"issue16-four-small"),str(RESULTS/"issue16-four-remaining/low-six")]
from charge_lp import rank
from match import Target,columns


def canonical(p):
    return min(tuple(sorted(tuple(c[i] for i in rows) for c in p)) for rows in permutations(range(3)))


def faces(delta):
    patterns=tuple(sorted({tuple(sorted(c)) for c in product(range(5),repeat=3) if sum(c)>=10}))
    assert patterns==((2,4,4),(3,3,4),(3,4,4),(4,4,4))
    seeds=set()
    for a,b,c,d in product(range(9),range(9),range(4),range(2)):
        sizes=(a,b,c,d)
        if d+c>3 or sum(sizes)>8:continue
        hs=tuple(sum(max(0,sum(t)-8-j)*n for t,n in zip(patterns,sizes)) for j in range(4))
        if any(h>(4-j)**2 for j,h in enumerate(hs)) or sum(n*rank(t) for t,n in zip(patterns,sizes))>64:continue
        if 13-hs[1]-hs[2]>delta:continue
        oriented=[list(combinations_with_replacement(sorted(set(permutations(t))),n)) for t,n in zip(patterns,sizes)]
        for groups in product(*oriented):
            seeds.add(canonical(sum(groups,())))
    return seeds


def extensions(primary,q,n,bans):
    from q21_partition import cost,compatible
    caps=(70*q+360-32*n,50*q+328-24*n,32*q+256-16*n,*((64,16,9,4,1,3)*4))
    table=[]
    angles=list(permutations(range(3)))
    stable=[p for p in angles if tuple(sorted(tuple(c[i] for i in p) for c in primary))==primary]
    labels=set()
    @lru_cache(None)
    def allowed(face):
        if not face:return True
        t=Target(face)
        return not any(t.embedding(b) for b in bans if len(b)<=len(face))
    def visit(i,remaining):
        if i==len(primary):
            key=min(tuple(sorted(tuple(c[j] for j in p)+(c[3],) for c in table)) for p in stable)
            if key in labels:return
            if not all(compatible(a,b) for a,b in combinations(key,2)):return
            for f in combinations(range(4),3):
                face=canonical(tuple(tuple(c[j] for j in f) for c in key if all(c[j] for j in f)))
                if not allowed(face):return
            labels.add(key)
            return
        lower=table[-1][3] if i and primary[i]==primary[i-1] else 0
        for v in range(lower,5):
            c=primary[i]+(v,)
            nxt=tuple(l-g for l,g in zip(remaining,cost(c)))
            if min(nxt)<0:continue
            table.append(c);visit(i+1,nxt);table.pop()
    visit(0,caps)
    return labels


def main():
    frozen=RESULTS/"issue16-four-remaining/extension-cores.txt"
    obstructions=[columns(s) for s in frozen.read_text().splitlines()]
    assert len(obstructions)==185
    known={}
    summary={}
    for q,n in [(21,57),(22,59),(23,61)]:
        fee=70*q+360-32*n
        delta=fee//8
        inputs=faces(delta)
        counts=Counter()
        live=[]
        for p in sorted(inputs):
            if p not in known:
                target=Target(p)
                known[p]=not any(target.embedding(ban) for ban in obstructions if len(ban)<=len(p))
            if known[p]:
                live.append(" ".join("".join(map(str,c)) for c in p))
                counts[len(p)]+=1
        summary[q]=dict(n=n,fee=fee,delta=delta,all=len(inputs),by_letters=counts,live=live)
        print(q,n,fee,delta,len(inputs),len(live),dict(counts))
    if len(sys.argv)>1:
        Path(sys.argv[1]).write_text(json.dumps(summary,indent=2)+"\n",encoding="ascii")
    if len(sys.argv)>2:
        sys.path.insert(0,str(RESULTS/"issue16-four-remaining"))
        for q in map(int,sys.argv[2:]):
            r=summary[q]
            allgroups=set()
            for i,s in enumerate(r["live"]):
                res=extensions(columns(s),q,r["n"],obstructions)
                groups=sorted(" ".join("".join(map(str,c)) for c in a) for a in res)
                print(q,i,len(groups),flush=True)
                allgroups.update(groups)
            print("extensions",q,len(allgroups))
            Path(sys.argv[1]).with_name(f"primary-{q}.txt").write_text("".join(s+"\n" for s in sorted(allgroups)))


if __name__=="__main__":main()
