"""Exhaust weighted low-face graphs, modulo the stabilizer of the placed anchor letters."""
from collections import Counter
from functools import lru_cache
from itertools import combinations,combinations_with_replacement,permutations,product
from pathlib import Path
import argparse
import json

from k127_anchors import anchor_data


@lru_cache(maxsize=None)
def anchor_maps(rows):
    if not rows:
        return [()]
    supports=tuple(zip(*rows))
    types=tuple(tuple(sorted(x for x in c if x)) for c in supports)
    n=len(rows)
    out=set()
    for p in permutations(range(len(types))):
        if any(types[i]!=types[j] for i,j in enumerate(p)):
            continue
        target=[tuple(row[i] for i in p) for row in rows]
        if sorted(target)!=list(rows):
            continue
        distinct=sorted(set(rows))
        sources=[[i for i,r in enumerate(rows) if r==t] for t in distinct]
        dest=[[i for i,r in enumerate(target) if r==t] for t in distinct]
        for perm in product(*(permutations(v) for v in dest)):
            order=[None]*n
            for domain,image in zip(sources,perm):
                for a,b in zip(domain,image):
                    order[a]=b
            out.add(tuple(order))
    return sorted(out)


def face_group(rows,known,n):
    maps={tuple(known.index(tuple(sorted(p[v] for v in t))) for t in known) for p in anchor_maps(rows)}
    return [a+b for a in sorted(maps) for b in permutations(range(len(known),n))]


def fill(degrees,pairs,allowed):
    matrix=[0]*len(pairs)
    n=len(degrees)
    def vertex(a,remaining):
        if a==n:
            yield tuple(matrix)
            return
        later=[(i,b) for i,(u,b) in enumerate(pairs) if u==a and allowed[i] and remaining[b]>0]
        demand=remaining[a]
        if demand>sum(remaining[b] for i,b in later):
            return
        def distribute(pos,left):
            if pos==len(later):
                if left==0:
                    yield from vertex(a+1,remaining)
                return
            i,b=later[pos]
            low=max(0,left-sum(remaining[v] for j,v in later[pos+1:]))
            for w in range(low,min(left,remaining[b])+1):
                matrix[i]=w
                remaining[b]-=w
                yield from distribute(pos+1,left-w)
                remaining[b]+=w
            matrix[i]=0
        yield from distribute(0,demand)
    yield from vertex(0,list(degrees))


def graphs(data):
    rows=tuple(map(tuple,data['rows']))
    fees,loads=anchor_data(rows)
    known=tuple(sorted(loads))
    used_marked=data['columns'].get('1244',0)
    assert used_marked in (0,1)
    for shape in data['shapes']:
        n=len(shape)
        pairs=list(combinations(range(n),2))
        pidx={p:i for i,p in enumerate(pairs)}
        group=face_group(rows,known,n)
        perms=[(p,tuple(pidx[tuple(sorted((p[i],p[j])))] for i,j in pairs)) for p in group]
        base=tuple(loads[t] for t in known)+(0,)*(n-len(known))
        allow=[j>=len(known) or len(set(known[i])&set(known[j]))==2 for i,j in pairs]
        gaps=list(combinations_with_replacement(range(n),data['gap']))
        seen=set()
        for ell in sorted(set(permutations(shape))):
            d0=tuple(4*l-w for l,w in zip(ell,base))
            if min(d0)<0:
                continue
            for holes in gaps:
                gap=tuple(holes.count(i) for i in range(n))
                if any(g>a for g,a in zip(gap,d0)):
                    continue
                for mark in (range(len(pairs)) if used_marked else [-1]):
                    if mark!=-1 and not allow[mark]:
                        continue
                    tagged=tuple(int(i==mark) for i in range(len(pairs)))
                    degrees=[a-g for a,g in zip(d0,gap)]
                    if mark!=-1:
                        for i in pairs[mark]:
                            degrees[i]-=2
                    if min(degrees)<0:
                        continue
                    assert sum(degrees)==2*data['columns'].get('1144',0)
                    signature=(ell,gap,tagged)
                    transformed=[(tuple(ell[x] for x in p),tuple(gap[x] for x in p),tuple(tagged[i] for i in ep))
                                 for p,ep in perms]
                    if min(transformed)!=signature:
                        continue
                    edge_maps=[ep for (p,ep),t in zip(perms,transformed) if t==signature]
                    for edges in fill(degrees,pairs,allow):
                        key=min(tuple(edges[i] for i in ep) for ep in edge_maps)
                        if (signature,key) in seen:
                            continue
                        seen.add((signature,key))
                        yield dict(rows=rows,known=known,ell=ell,gap=gap,mark=mark,edges=key)


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('anchors',type=Path)
    cli.add_argument('--out',type=Path)
    args=cli.parse_args()
    count=Counter()
    records=[]
    for i,line in enumerate(args.anchors.read_text(encoding='utf8').splitlines()):
        anchor=json.loads(line)
        for g in graphs(anchor):
            records.append(dict(anchor=i,profile=anchor['profile'],spare=anchor['spare'],**g))
            count[anchor['profile']]+=1
    if args.out:
        args.out.write_text(''.join(json.dumps(v)+'\n' for v in records),encoding='utf8')
    print(json.dumps(dict(graphs=len(records),profiles=count,max_faces=max(len(g['ell']) for g in records))))
