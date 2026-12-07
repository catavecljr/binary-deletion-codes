"""Stream both 127-word constructions, with all claimed alphabet labels present."""
from array import array
from collections import Counter
from hashlib import sha256
from itertools import combinations
from math import comb
from pathlib import Path
import argparse
import json
import struct
import sys


K=127
C=comb(K,3)
D=comb(K-1,2)


def cyclic(faces):
    owner={}
    for face in faces:
        if face in owner:
            continue
        for shift in range(K):
            shifted=tuple(sorted((v+shift)%K for v in face))
            assert shifted not in owner
            owner[shifted]=(face[0]+shift)%K
    assert sorted(Counter(owner.values()).values())==[2625]*K
    return owner


def rows(side):
    from earlier import assign_shorts,demands,padding,recipe,square,weak_square
    faces=list(combinations(range(K),3))
    if side==80:
        selected=cyclic(faces)
        transfers,weak={},{}
        edges=[(v,v+1) for v in range(0,K-1,2)]+[(0,K-1)]
        n=24*D+4
    else:
        forced,transfers,weak,lows,targets=recipe(K,side)
        n,quotas,core,degrees,spare=demands(K,side,transfers,weak,lows,targets)
        assert len(forced)==92 and len(transfers)==79 and len(weak)==13 and spare==2
        assert quotas==[2625]*K and Counter(core)=={189005:123,189001:4}
        selected=assign_shorts(K,forced,quotas)
        edges=padding(degrees,spare)
    first={}
    label=0
    for face in faces:
        first[face]=label
        label+=7+(face in transfers)
    assert label+len(edges)==7*C+(64 if side==80 else 81)
    blocks={x:square(x) for x in range(4)}
    cut=weak_square()
    for v in range(K):
        prefix=[label+i for i,(a,_) in reversed(list(enumerate(edges))) if a==v]
        suffix=[label+i for i,(_,b) in enumerate(edges) if b==v]
        line=array('I')
        for x in prefix:
            line.extend([x]*4)
        pieces=[]
        for a,b in combinations([u for u in range(K) if u!=v],2):
            face=tuple(sorted((a,b,v)))
            pieces.append(((v-a)*(v-b),face))
        for _,f in sorted(pieces):
            short=selected[f]
            if f in weak:
                a,b,_=weak[f]
                blocks_here=cut
            elif f in transfers:
                a,b,_,x=transfers[f]
                blocks_here=blocks[x]
            else:
                a,b=(u for u in f if u!=short)
                blocks_here=blocks[0]
            block=blocks_here[(a,b,short).index(v)]
            base=first[f]
            line.extend(base+x for x in block)
        for x in suffix:
            line.extend([x]*4)
        assert len(line)==n+4*(side==80 and v==0)
        del line[n:]
        if side==80 and v==0:
            used=set()
            refined=set()
            for i,x in enumerate(line):
                if x in used and x not in refined:
                    line[i]=label+len(edges)+len(refined)
                    refined.add(x)
                    if len(refined)==16:
                        break
                used.add(x)
            assert len(refined)==16
        yield line


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--side',type=int,choices=(80,81),required=True)
    cli.add_argument('--words',type=Path,required=True)
    cli.add_argument('--uniform-dir',type=Path)
    args=cli.parse_args()
    if args.uniform_dir:
        sys.path.insert(0,str(args.uniform_dir.resolve()))
    q=7*C+args.side
    n=24*D+4+(args.side==81)
    seen=bytearray(q)
    with args.words.open('wb') as out:
        header=struct.pack('<4sIII',b'FAN1',K,q,n)
        out.write(header)
        h=sha256(header)
        size=0
        for row in rows(args.side):
            assert row.itemsize==4 and len(row)==n
            count=Counter(row)
            assert min(count)>=0 and max(count)<q and max(count.values())<=4
            for x in count:
                seen[x]=1
            if sys.byteorder!='little':
                row.byteswap()
            contents=row.tobytes()
            out.write(contents)
            h.update(contents)
            size+=1
    assert size==K and sum(seen)==q and args.words.stat().st_size==16+4*K*n
    print(json.dumps(dict(k=K,q=q,n=n,actual_labels=sum(seen),bytes=args.words.stat().st_size,
                          sha256=h.hexdigest())))
