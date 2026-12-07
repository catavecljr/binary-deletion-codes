"""Generate the 73-row lower witness at s=46 and the attained upper endpoint at s=47."""
from array import array
from collections import Counter
from hashlib import sha256
from itertools import combinations
from math import comb,prod
from pathlib import Path
import argparse
import json
import struct
import sys


K=73


def lower():
    from earlier import square
    faces=list(combinations(range(K),3))
    owner={}
    for f in faces:
        if f in owner:
            continue
        for shift in range(K):
            t=tuple(sorted((a+shift)%K for a in f))
            assert t not in owner
            owner[t]=(f[0]+shift)%K
    assert sorted(Counter(owner.values()).values())==[852]*K
    local=square(0)
    pieces=[[] for _ in range(K)]
    for index,f in enumerate(faces):
        short=owner[f]
        long=[v for v in f if v!=short]
        for role,v in enumerate(long+[short]):
            key=prod(v-u for u in f if v!=u)
            pieces[v].append((key,f,index,role))
    edges=[(v,v+1) for v in range(0,K-1,2)]+[(0,K-1)]
    base=7*len(faces)
    for v in range(K):
        row=array('I')
        for e,(a,b) in reversed(list(enumerate(edges))):
            if a==v:
                row.extend([base+e]*4)
        for _,_,idx,role in sorted(pieces[v]):
            row.extend(7*idx+x for x in local[role])
        for e,(a,b) in enumerate(edges):
            if b==v:
                row.extend([base+e]*4)
        assert len(row)==61348+4*(v==0)
        del row[61348:]
        if v==0:
            seen=set()
            refined=set()
            for i,x in enumerate(row):
                if x in seen and x not in refined:
                    row[i]=base+len(edges)+len(refined)
                    refined.add(x)
                    if len(refined)==9:
                        break
                seen.add(x)
            assert len(refined)==9
        yield row


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--side',type=int,choices=(46,47),required=True)
    p.add_argument('--words',type=Path,required=True)
    p.add_argument('--uniform-dir',type=Path)
    a=p.parse_args()
    if a.uniform_dir is not None:
        sys.path.insert(0,str(a.uniform_dir.resolve()))
    from earlier import words
    rows=lower() if a.side==46 else words(K,47)
    n=61348+(a.side==47)
    q=7*comb(K,3)+a.side
    used=bytearray(q)
    size=0
    with a.words.open('wb') as f:
        head=struct.pack('<4sIII',b'FAN1',K,q,n)
        f.write(head)
        digest=sha256(head)
        for row in rows:
            assert len(row)==n
            counts=Counter(row)
            assert max(counts.values())<=4 and all(0<=x<q for x in counts)
            for x in counts:
                used[x]=1
            data=array('I',row)
            assert data.itemsize==4
            if sys.byteorder!='little':
                data.byteswap()
            block=data.tobytes()
            f.write(block)
            digest.update(block)
            size+=1
    assert size==K and sum(used)==q and a.words.stat().st_size==16+4*K*n
    print(json.dumps(dict(k=K,q=q,n=n,words=size,used_symbols=sum(used),bytes=a.words.stat().st_size,
                          sha256=digest.hexdigest())))


if __name__=='__main__':
    main()
