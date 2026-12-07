"""Embed the k=135 abstract positive-deficit faces as distinct three-subsets."""
from itertools import combinations, permutations
from pathlib import Path
import json
import sys


def display(masks,n):
    return [frozenset(v for v,s in enumerate(masks) if s>>i&1) for i in range(n)]


def embeddings(case):
    n=len(case["ell"])
    edges=list(combinations(range(n),2))
    w=dict(zip(edges,case["edge_multiplicities"]))
    marked=case["J"]
    def extend(masks, order):
        if len(order)==n:
            yield tuple(sorted(sum((1<<a) for i,a in enumerate(order) if m>>i&1) for m in masks))
            return
        remaining=set(range(n))-set(order)
        def adjacent(a,b):
            return w[tuple(sorted((a,b)))]>0
        a=max(remaining,key=lambda v:(sum(adjacent(v,b) for b in order),-v))
        previous=display(masks,len(order))
        for fresh in range(4):
            for old in combinations(range(len(masks)),3-fresh):
                face=frozenset(old).union(range(len(masks),len(masks)+fresh))
                if face in previous or any(adjacent(a,b) and len(face&other)!=2
                                           for b,other in zip(order,previous)):
                    continue
                bit=1<<len(order)
                new=tuple(sorted([s+(bit if i in old else 0) for i,s in enumerate(masks)]+[bit]*fresh))
                if new in seen[len(order)]:
                    continue
                seen[len(order)].add(new)
                yield from extend(new,order+(a,))
    seen=[set() for _ in range(n)]
    # ABX, ABY, AXY, BXY; their memberships distinguish X and Y.
    initial=(7,11,13,14) if marked else (1,1,1)
    order=tuple(range(4)) if marked else (0,)
    orbits=set()
    perms=[]
    for p in permutations(range(n)):
        if marked and (p[:2]!=(0,1) or set(p[2:4])!={2,3}):continue
        if tuple(case["ell"][i] for i in p)!=tuple(case["ell"]):continue
        if all(w[e]==w[tuple(sorted((p[e[0]],p[e[1]])))] for e in edges):
            perms.append([sum(1<<p[i] for i in range(n) if m>>i&1) for m in range(1<<n)])
    for masks in extend(initial,order):
        key=min(tuple(sorted(p[m] for m in masks)) for p in perms)
        if key not in orbits:
            orbits.add(key)
            yield key


def geometry(case, masks):
    n=len(case["ell"]); faces=display(masks,n); k=len(masks)
    P={}; U={}; fees=[0]*k; columns=[]
    def insert(frequencies):
        columns.append(tuple(frequencies.get(i,0) for i in range(k)))
        for face in combinations(frequencies,3):
            t=tuple(sorted(face)); col="".join(str(frequencies[v]) for v in t)
            target=P if sorted(col)==["1","4","4"] and sorted(frequencies.values())==[1,1,4,4] else U
            target.setdefault(t,[]).append(col)
    if case["J"]:
        ab=faces[0]&faces[1]; x,=faces[0]-ab; y,=faces[1]-ab
        for v in ab:fees[v]=3
        fees[x]=1
        insert({**dict.fromkeys(ab,1),x:3,y:4})
    for (a,b),w in zip(combinations(range(n),2),case["edge_multiplicities"]):
        if w:
            both=faces[a]&faces[b];strong=faces[a]^faces[b]
            assert len(both)==len(strong)==2
            for _ in range(w):insert({**dict.fromkeys(both,1),**dict.fromkeys(strong,4)})
    result=[]
    loss={tuple(sorted(t)):l for t,l in zip(faces,case["ell"])}
    for t in sorted(set(U)|set(P)):
        ell=loss.get(t,0); unsel=U.get(t,[])
        assert sum(3 if sorted(col)==["1","3","4"] else 1 for col in unsel)==4*ell
        result.append(dict(vertices=t,ell=ell,U=unsel,P=P.get(t,[]),gap=0))
    return dict(k=k,J=case["J"],fees=fees,faces=result,columns=columns)


if __name__=="__main__":
    src,dst=map(Path,sys.argv[1:])
    counts={}
    with dst.open("w",encoding="utf8") as out:
        for i,line in enumerate(src.read_text().splitlines()):
            case=json.loads(line)
            for masks in embeddings(case):
                row=geometry(case,masks); row["graph"]=i
                out.write(json.dumps(row)+"\n")
                key=(row["J"],row["k"])
                counts[key]=counts.get(key,0)+1
    print(json.dumps([dict(J=j,vertices=k,count=v) for (j,k),v in sorted(counts.items())]))
