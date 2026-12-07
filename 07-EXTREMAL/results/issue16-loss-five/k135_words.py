"""Materialize either exact k=135 witness as FAN1 little-endian uint32 words."""
import argparse
from array import array
from collections import Counter, defaultdict, deque
from hashlib import sha256
from itertools import combinations
from math import comb, prod
from pathlib import Path
import json
import struct
import sys


K=135
FACES=comb(K,3)
D=comb(K-1,2)


def cyclic_shorts(k, lows):
    """All size-k orbits give one short per vertex; the short orbit supplies lows."""
    assert k%3==0 and len(lows)==k//3
    chosen={}
    q=k//3
    for face in combinations(range(k),3):
        if face in chosen:
            continue
        a,b,c=face
        if b-a==c-b==q:
            chosen[face]=a
            continue
        for d in range(k):
            image=tuple(sorted((x+d)%k for x in face))
            assert image not in chosen
            chosen[image]=(a+d)%k
    perm=sorted(lows)+sorted(set(range(k))-set(lows))
    return {tuple(sorted(perm[v] for v in f)):perm[c] for f,c in chosen.items()}


def force_shorts(chosen,forced):
    """Move short designations along alternating paths to restore the original quotas."""
    target=Counter(chosen.values())
    chosen.update(forced)
    degree=Counter(chosen.values())
    arcs=defaultdict(list)
    def record(face,owner):
        for v in face:
            if v!=owner:
                arcs[owner,v].append(face)
    for face,owner in chosen.items():
        if face not in forced:
            record(face,owner)
    moves=0
    while any(degree[v]>target[v] for v in target):
        source=next(v for v in sorted(target) if degree[v]>target[v])
        todo=deque([source])
        parent={source:None}
        end=None
        while todo and end is None:
            u=todo.popleft()
            for v in sorted(target):
                if v in parent:
                    continue
                bucket=arcs[u,v]
                while bucket and chosen[bucket[-1]]!=u:
                    bucket.pop()
                if not bucket:
                    continue
                parent[v]=(u,bucket[-1])
                if degree[v]<target[v]:
                    end=v
                    break
                todo.append(v)
        assert end is not None
        v=end
        while v!=source:
            u,face=parent[v]
            assert face not in forced and chosen[face]==u
            chosen[face]=v
            record(face,v)
            v=u
            moves+=1
        degree[source]-=1
        degree[end]+=1
    assert Counter(chosen.values())==target and all(chosen[f]==c for f,c in forced.items())
    return moves


def recipe(side):
    from earlier import recipe as existing_recipe, demands, padding
    if side==85:
        lows=set(range(K//3))
        cycle=[(i,(i+1)%(K//3)) for i in range(K//3)]
        cover=[(i,i+1) for i in range(0,K//3-1,2)]+[(K//3-1,0)]
        edges=[tuple(sorted(e)) for e in cycle+cover]
        return {},{},{},lows,edges,24*D+4
    forced,splits,deleted,lows,targets=existing_recipe(K,86)
    n,quotas,_,degrees,spare=demands(K,86,splits,deleted,lows,targets)
    assert sorted(quotas)==[D//3]*(2*K//3)+[D//3+1]*(K//3)
    return forced,splits,deleted,lows,padding(degrees,spare),n


def produce(side,path):
    from earlier import square,weak_square
    forced,splits,deleted,lows,edges,n=recipe(side)
    chosen=cyclic_shorts(K,lows)
    moves=force_shorts(chosen,forced) if forced else 0
    quotas=Counter(chosen.values())
    assert all(quotas[v]==D//3+(v in lows) for v in range(K))
    patterns={i:square(i) for i in range(4)}
    patterns[-1]=weak_square()
    pieces=[[] for _ in range(K)]
    offset=0
    for face in combinations(range(K),3):
        c=chosen[face]
        if face in deleted:
            a,b,short=deleted[face]
            assert short==c
            code=-1
        elif face in splits:
            a,b,short,code=splits[face]
            assert short==c and code in (1,2,3)
        else:
            a,b=(v for v in face if v!=c)
            code=0
        for role,i in enumerate((a,b,c)):
            deriv=prod(i-j for j in face if j!=i)
            pieces[i].append((deriv,face,offset,code,role))
        offset+=7+(code>0)
    fronts=[[] for _ in range(K)]
    backs=[[] for _ in range(K)]
    for a,b in edges:
        assert a<b
        fronts[a].append(offset)
        backs[b].append(offset)
        offset+=1
    q=7*FACES+side
    needed=q-offset
    assert (n,needed)==((213868,17) if side==85 else (213869,0))
    info=dict(k=K,q=q,n=n,short_orbits=D//3,exceptional_faces=K//3,forced=len(forced),
              moves=moves,splits=len(splits),deleted=len(deleted),full_edges=len(edges),
              original_alphabet=offset)
    if path is None:
        info['materialized']=False
        return info
    present=bytearray(q)
    changed=[]
    digest=sha256()
    excess=[]
    with path.open('wb') as stream:
        header=struct.pack('<4sIII',b'FAN1',K,q,n)
        digest.update(header)
        stream.write(header)
        for v in range(K):
            row=array('I')
            assert row.itemsize==4
            for c in reversed(fronts[v]):
                row.extend([c]*4)
            for _,_,base,code,role in sorted(pieces[v]):
                row.extend(base+x for x in patterns[code][role])
            for c in backs[v]:
                row.extend([c]*4)
            assert len(row)>=n
            excess.append(len(row)-n)
            del row[n:]
            if v==0 and needed:
                seen=set()
                split=set()
                for j,c in enumerate(row):
                    if c in seen and c not in split:
                        fresh=offset+len(split)
                        row[j]=fresh
                        changed.append([v,j,c,fresh])
                        split.add(c)
                        if len(split)==needed:
                            break
                    seen.add(c)
                assert len(split)==needed
            counts=Counter(row)
            assert max(counts.values())<=4
            for c in counts:
                present[c]=1
            if sys.byteorder!='little':
                row.byteswap()
            data=row.tobytes()
            stream.write(data)
            digest.update(data)
    assert sum(present)==q
    assert Counter(excess)==(Counter({0:K-1,4:1}) if side==85 else Counter({0:K}))
    assert path.stat().st_size==16+4*K*n
    info.update(materialized=True,sha256=digest.hexdigest(),bytes=path.stat().st_size,
                used_symbols=sum(present),surplus_by_row=excess,refinements=changed)
    return info


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--side',type=int,choices=(85,86),required=True)
    parser.add_argument('--words',type=Path)
    parser.add_argument('--uniform-dir',type=Path)
    args=parser.parse_args()
    if args.uniform_dir is not None:
        sys.path.insert(0,str(args.uniform_dir.resolve()))
    print(json.dumps(produce(args.side,args.words)))
