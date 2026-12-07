"""Join private three-row deficit menus to the actual sparse four-row degrees."""
from collections import Counter
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, product
import gzip
import json
import os
from pathlib import Path
import sys
from zipfile import ZipFile

from census import projections, rank
from geometry import lengths, subsets
from projected_residues import allowance, allowed_face, permitted, price_states

here=Path(__file__).resolve().parent
digests=("dd53dad8afc1c5768db96ba646d6fa1d1eb9d62b596618a508e2848ca5a04fc0","66c3142b37c1d5b0e37457a584ff8fd365283cc8cf63f1afb5c1254eca704cc9","873dbc5c64a6753643b9fef60358a0f1e72fbd9f73928f93bef1845610f594b1","152c3b0959156313c180e335301de422f0fa2aa7340d19ac6ba46bc0d79ce515","75508716344a973c8925e760bc3fd2d46fdbf79567bf3101463be5fa821eec50")
def inputs(h):
    path=here/f"fewer-{h}.zip"
    assert sha256(path.read_bytes()).hexdigest()==digests[h-1]
    with ZipFile(path) as z:
        for line in z.read("SHA256SUMS").decode().splitlines():
            d,n=line.split(maxsplit=1)
            assert sha256(z.read(n.removeprefix("./"))).hexdigest()==d
        assert z.read("head.txt").decode().strip()=="850fadd156479a4aa5e34f58e2bf662774d1aa5e" and int(z.read("census.exit.txt"))==0
        data=gzip.decompress(z.read("layouts.jsonl.gz"))
        assert sha256(data).hexdigest()==z.read("physical.sha256").decode().split()[0]
        rows=list(map(json.loads,data.splitlines()))
        totals=json.loads(z.read("census.stdout"))
        assert len(rows)==sum(totals["passing"].values()) and totals["h"]==h
        return rows

kinds=[]
for c in product(range(1,5),repeat=3):
    loss=tuple(4-v for v in c)
    fee=rank(c)-4*(sum(c)-8)
    assert fee>=0
    kinds.append((loss,fee,int(sum(c)==12),int(sum(c)>=11)))
kinds.sort(key=lambda k:k[1])
@lru_cache(maxsize=180000)
def cheapest(e,deficits,full,heavy):
    if min(deficits)<0 or max(deficits)>3*e or full<0 or heavy<0:return 100
    if e==0:return 0
    best=100
    for col,fee,f,h in kinds:
        if fee>=best:break
        remaining=tuple(sorted(x-y for x,y in zip(deficits,col)))
        best=min(best,fee+cheapest(e-1,remaining,full-f,heavy-h))
    return best

@lru_cache(maxsize=72000)
def menu(pub,e,ell):
    fee=4*ell-sum(map(rank,pub))
    full=1-sum(sum(c)==12 for c in pub)
    heavy=3-sum(sum(c)>=11 for c in pub)
    if min(full,heavy,fee)<0:return ()
    total=4*e-16+ell
    out=[]
    for i in range(3*e+1):
        for j in range(max(0,total-i-3*e),min(3*e,total-i)+1):
            d=(i,j,total-i-j)
            if cheapest(e,tuple(sorted(d)),full,heavy)>fee:continue
            a=tuple(4*e-x for x in d)
            vectors=[(n,tuple(sorted(x+y for x,y in zip(a,v)))) for n,v in subsets(e,pub)]
            if all(lengths(n,w) and allowed_face(n,w) for n,w in vectors):
                out.append(d)
    return tuple(out)

@lru_cache(None)
def sparse(s,deficit):
    if s==0:return {(0,0,0,0)} if deficit==0 else set()
    out=set()
    for c in product(range(5),repeat=4):
        if sum(x>0 for x in c)!=2:continue
        cost=8-sum(c)
        if cost>deficit:continue
        for b in sparse(s-1,deficit-cost):
            out.add(tuple(x+y for x,y in zip(b,c)))
    return out

def first(high,capacity):
    h=len(high)
    H=tuple(map(sum,zip(*high)))
    pubs=tuple(tuple(sorted(cols)) for cols in zip(*(projections(c) for c in high)))
    conditions=sorted({(s,a["deficit"]) for a in capacity for s in a["sparse"]})
    states={m:price_states(high,conditions,m) for m in (4,12)}
    @lru_cache(None)
    def attainable(s,d):
        budgets={m:allowance(high,s,d,m) for m in (4,12)}
        return [b for b in sparse(s,d) if all(permitted(b,budgets[m],states[m],m) for m in (4,12))]
    for a in capacity:
        if not any(attainable(s,a["deficit"]) for s in a["sparse"]):continue
        options=[]
        for i,(pub,ell,es) in enumerate(zip(pubs,a["ell"],a["private_sizes"])):
            face={}
            for e in es:
                vals=menu(pub,e,ell)
                if vals:face[e]=[d[:i]+(0,)+d[i:] for d in vals]
            options.append(face)
        for es in product(*options):
            s=25-h-sum(es)
            if s not in a["sparse"]:continue
            base=tuple(H[i]+4*(sum(es)-e)-65 for i,e in enumerate(es))
            targets=[tuple(x+y for x,y in zip(base,v)) for v in attainable(s,a["deficit"])]
            targets=[r for r in targets if min(r)>=0]
            if not targets:continue
            upper=tuple(map(max,zip(*targets)))
            faces=[]
            for i,e in enumerate(es):
                faces.append([v for v in options[i][e] if all(x<=y for x,y in zip(v,upper))])
            if not all(faces):continue
            faces.sort(key=len)
            def sums(A,B):
                return {tuple(x+y for x,y in zip(v,w)) for v in A for w in B}
            left=sums(faces[0],faces[3])
            right=sums(faces[1],faces[2])
            if len(left)>len(right):left,right=right,left
            for t in targets:
                if any(tuple(y-x for x,y in zip(v,t)) in right for v in left):
                    return dict(ell=a["ell"],private_count=es,sparse_count=s,sparse_rows=[x-y for x,y in zip(t,base)],sparse_deficit=a["deficit"])
    return None

if __name__=="__main__":
    h,shard=map(int,sys.argv[1:])
    rows=inputs(h)
    records=[]
    for i in range(shard,len(rows),12):
        r=rows[i]
        records.append(dict(index=i,high=r["high"],example=first(tuple(map(tuple,r["high"])),r["capacities"])))
    out=dict(head=os.environ["GITHUB_SHA"],h=h,shard=shard,orbits=len(rows),records=records)
    Path("evidence/rank-rows.json").write_text(json.dumps(out,separators=(",",":"))+"\n")
    print(json.dumps(dict(h=h,shard=shard,checked=len(records),passing=sum(r["example"] is not None for r in records))))
