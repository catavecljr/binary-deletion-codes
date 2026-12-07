"""Embed low faces as actual triples, orient the 1244 if present and emit every marked face."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations
from pathlib import Path
import argparse
import json

from k127_anchors import anchor_data
from k127_cases import INFO
from k127_graphs import face_group
from odd_unit_three import FACES


def core(rows,faces,edges,tag,orientation):
    n=len(rows)
    cols=list(zip(*rows)) if rows else []
    pairs=list(combinations(range(len(faces)),2))
    for i,((a,b),multiplicity) in enumerate(zip(pairs,edges)):
        if not multiplicity and i!=tag:
            continue
        weak=faces[a]&faces[b]
        strong=faces[a]^faces[b]
        assert len(weak)==len(strong)==2
        pure=tuple(1 if v in weak else 4 if v in strong else 0 for v in range(n))
        cols.extend([pure]*multiplicity)
        if i==tag:
            assert orientation in weak
            cols.append(tuple(2 if v==orientation else x for v,x in enumerate(pure)))
    return sorted(cols)


def properties(cols,low,spare):
    k=len(cols[0])
    affected={}
    fee=[0]*k
    for c in cols:
        pos=sorted((x,v) for v,x in enumerate(c) if x)
        label=''.join(str(x) for x,v in pos)
        _,_,weights,chosen=INFO[label]
        for i,(x,v) in enumerate(pos):
            fee[v]+=((sum(i in t for t in chosen)-1)*x)%4
        for t,w in zip(FACES,weights):
            face=tuple(sorted(pos[i][1] for i in t))
            rec=affected.setdefault(face,dict(P=[],U=[],w=0))
            rec['P' if t in chosen else 'U'].append(''.join(str(c[v]) for v in face))
            rec['w']+=w
    result=[]
    for t,r in sorted(affected.items()):
        ell,g=low.get(t,(0,0))
        assert r['w']+g==4*ell
        result.append(dict(vertices=t,ell=ell,gap=g,P=sorted(r['P']),U=sorted(r['U'])))
    assert all(t in affected for t in low)
    return dict(k=k,fees=fee,spare=spare,columns=cols,faces=result)


def embeddings(graph):
    known=tuple(map(tuple,graph['known']))
    initial=tuple(map(tuple,graph['rows']))
    ell=tuple(graph['ell'])
    gaps=tuple(graph['gap'])
    n=len(ell)
    pairs=list(combinations(range(n),2))
    pi={p:i for i,p in enumerate(pairs)}
    tag=graph['mark']
    edges=tuple(graph['edges'])
    adjacent={p for i,p in enumerate(pairs) if edges[i] or i==tag}
    face_perms=[]
    for perm in face_group(initial,known,n):
        ep=[pi[tuple(sorted((perm[i],perm[j])))] for i,j in pairs]
        if tuple(ell[i] for i in perm)!=ell or tuple(gaps[i] for i in perm)!=gaps:
            continue
        if tag!=-1 and ep[tag]!=tag:
            continue
        if tuple(edges[i] for i in ep)!=edges:
            continue
        face_perms.append([sum(1<<perm[i] for i in range(n) if m>>i&1) for m in range(1<<n)])
    types=tuple(tuple(sorted(x for x in col if x)) for col in zip(*initial))
    column_perms=[p for p in permutations(range(len(types))) if all(types[i]==types[j] for i,j in enumerate(p))]
    start=tuple(sorted((r,sum(1<<i for i,t in enumerate(known) if v in t)) for v,r in enumerate(initial)))
    layers=[set() for _ in range(n)]
    found=set()
    def complete(pts):
        faces=[frozenset(v for v,(_,mask) in enumerate(pts) if mask>>i&1) for i in range(n)]
        orient=(-1,) if tag==-1 else sorted(faces[pairs[tag][0]]&faces[pairs[tag][1]])
        for special in orient:
            key=min(tuple(sorted((tuple(r[i] for i in p),image[mask],v==special) for v,(r,mask) in enumerate(pts)))
                    for p in column_perms for image in face_perms)
            if key in found:
                continue
            found.add(key)
            rows=tuple(r for r,_ in pts)
            low={tuple(sorted(t)):(l,g) for t,l,g in zip(faces,ell,gaps)}
            yield properties(core(rows,faces,edges,tag,special),low,graph['spare'])
    def visit(pts,order):
        if len(order)==n:
            yield from complete(pts)
            return
        remaining=[i for i in range(n) if i not in order]
        def touches(a,b):
            return tuple(sorted((a,b))) in adjacent
        current=max(remaining,key=lambda v:(sum(touches(v,i) for i in order),-v))
        oldfaces=[frozenset(v for v,(_,m) in enumerate(pts) if m>>i&1) for i in order]
        empty=(0,)*len(types)
        for used in range(min(3,len(pts))+1):
            for old in combinations(range(len(pts)),used):
                proposed=frozenset(old)|frozenset(range(len(pts),len(pts)+3-used))
                if proposed in oldfaces or any(touches(current,i) and len(t&proposed)!=2 for i,t in zip(order,oldfaces)):
                    continue
                bit=1<<current
                nxt=tuple(sorted([(r,m+(bit if v in proposed else 0)) for v,(r,m) in enumerate(pts)]
                                 +[(empty,bit)]*(3-used)))
                if nxt in layers[len(order)]:
                    continue
                layers[len(order)].add(nxt)
                yield from visit(nxt,order+(current,))
    yield from visit(start,tuple(range(len(known))))


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('graphs',type=Path)
    cli.add_argument('--start',type=int,default=0)
    cli.add_argument('--stop',type=int)
    cli.add_argument('--out',type=Path)
    args=cli.parse_args()
    raw=args.graphs.read_text(encoding='utf8').splitlines()
    counts=Counter()
    kdist=Counter()
    stream=args.out.open('w',encoding='utf8') if args.out else None
    try:
        for idx in range(args.start,min(len(raw),args.stop if args.stop is not None else len(raw))):
            graph=json.loads(raw[idx])
            for value in embeddings(graph):
                counts[graph['profile']]+=1
                kdist[value['k']]+=1
                if stream:
                    stream.write(json.dumps(dict(graph=idx,profile=graph['profile'],**value))+'\n')
    finally:
        if stream:stream.close()
    print(json.dumps(dict(cores=sum(counts.values()),by_profile=counts,by_rows=kdist)))
