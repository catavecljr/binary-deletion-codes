"""Rebuild the s=0 codes and verify the nine modulo-twelve projection prices."""
from collections import Counter
from itertools import combinations, combinations_with_replacement
import json
from math import comb,prod
from earlier import assign_shorts,square
from four_block import WORDS_25,lcs_lis
from projected_price import rank


def check_prices():
    pair=((0,2,3),(1,2,3))
    one=((1,2,3),)
    cases={'1144':pair,'1234':one,'1244':pair,'1334':one,'1344':pair,'1444':pair,
           '2244':pair,'2344':pair,'11144':((0,3,4),(1,3,4),(2,3,4))}
    checked=[]
    for h in (4,5,6):
        for f in combinations_with_replacement(range(1,5),h):
            g=sum(f)-8
            d=sum(rank(t) for t in combinations(f,3))-4*g
            sig=''.join(map(str,f))
            assert (2*(h-3+6*g)>5*d)==(sig in cases)
            if sig not in cases:
                continue
            faces=cases[sig]
            v=sum(sum(f[i] for i in face)-8 for face in faces)
            deg=Counter(i for face in faces for i in face)
            J=sum((1-deg[i])*f[i]%12!=0 for i in range(h))
            charge=3*(len(faces)-1)+6*(g-v)+J
            assert 2*charge<=5*d
            checked.append([sig,charge,d])
    return checked


def construct(k,word_dir=None):
    C,d=comb(k,3),comb(k-1,2)
    high=2*k//3 if k%3==0 else 0
    lows=set(range(high,k)) if high else set()
    groups=[tuple(range(4*i,4*i+4)) for i in range(high//4)]
    forced,inside={},set()
    parts=[[] for _ in range(k)]
    offset=0
    for p in groups:
        for face,c in zip(combinations(p,3),(p[0],p[1],p[0],p[1])):
            inside.add(face)
            forced[face]=c
        for i,word in zip(p,WORDS_25):
            parts[i].append((0,p,[offset+int(ch,36) for ch in word]))
        offset+=25
    deleted=None
    if high%4:
        deleted=(high-2,high-1,high)
        forced[deleted]=high
    quotas=[(d+2)//3 if i in lows else d//3 for i in range(k)]
    for f,c in assign_shorts(k,forced,quotas).items():
        if f in inside:
            continue
        a,b=(i for i in f if i!=c)
        for i,piece in zip((a,b,c),square(0)):
            if f==deleted:
                piece=[v-1 for v in piece if v]
            key=prod(i-j for j in f if j!=i)
            parts[i].append((key,f,[offset+v for v in piece]))
        offset+=7-(f==deleted)
    rows=[[v for _,_,piece in sorted(pp) for v in piece] for pp in parts]
    ends=sorted([i for p in groups for i in p[2:]]+[i for i in lows for _ in range(2)])
    half=len(ends)//2
    for i,j in zip(ends[:half],ends[half:]):
        assert i<j
        rows[i][:0]=[offset]*4
        rows[j].extend([offset]*4)
        offset+=1
    n=24*d-(k%3==0)
    assert offset==7*C and min(map(len,rows))==n
    rows=[row[:n] for row in rows]
    assert all(max(Counter(row).values())<=4 for row in rows)
    pair=Counter(lcs_lis(a,b) for a,b in combinations(rows,2))
    assert max(pair)<=4
    if word_dir is not None:
        from pathlib import Path
        import gzip
        root=Path(word_dir);root.mkdir(parents=True,exist_ok=True)
        with gzip.open(root/f'k-{k}.jsonl.gz','wt',encoding='ascii') as out:
            for word in rows:
                print(json.dumps(word,separators=(',',':')),file=out)
    return dict(k=k,q=offset,n=n,lcs=dict(pair))


if __name__=='__main__':
    print(json.dumps(dict(prices=check_prices(),codes=[construct(k) for k in range(4,16)])))
