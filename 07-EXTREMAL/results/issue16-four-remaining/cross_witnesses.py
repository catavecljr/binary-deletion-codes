"""Construct the 14-, 15-, 18- and 19-symbol four-word witnesses. Python standard library only."""

from collections import Counter
from itertools import combinations
import json


PAIR_SHORT = (1,0,3,2)
PAIR_ORDER = ((2,1,3),(3,0,2),(0,3,1),(1,2,0))
PAIR_HIGH = ('00001','10000','11110','01111')
OTHER_SHORT = (2,3,0,1)
OTHER_ORDER = ((3,2,1),(2,3,0),(1,0,3),(0,1,2))
CASES = (
    (14,39,3,PAIR_HIGH,PAIR_SHORT,PAIR_ORDER),
    (15,41,3,('00001122','02210210','1120000','22221111'),OTHER_SHORT,OTHER_ORDER),
    (18,49,4,PAIR_HIGH,PAIR_SHORT,PAIR_ORDER),
    (19,51,4,('22220000','2102111','00012222','1111020'),OTHER_SHORT,OTHER_ORDER),
)


def lcs(left,right):
    scores=[0]*(len(right)+1)
    for a in left:
        diag=0
        for j,b in enumerate(right,1):
            old=scores[j]
            scores[j]=diag+1 if a==b else max(scores[j],scores[j-1])
            diag=old
    return scores[-1]


def bit_lcs(left,right):
    masks={}
    for i,b in enumerate(right):
        masks[b]=masks.get(b,0) | (1<<i)
    used=0
    for a in left:
        x=used | masks.get(a,0)
        used=x & ~(x-(2*used+1))
    return used.bit_count()


def build(q,n,f,high,short,order):
    vertex=range(4)
    offset=1+max(int(c) for w in high for c in w)
    assert offset+4*f==q and max(lcs(a,b) for a,b in combinations(high,2))<=4
    faces=[{} for _ in vertex]
    for i,j in combinations(vertex,2):
        a,b=sorted(set(vertex)-{i,j})
        assert (order[i].index(a)-order[i].index(b))*(order[j].index(a)-order[j].index(b))<0
    for d,s in enumerate(short):
        inc,dec=sorted(set(vertex)-{d,s},key=lambda i:order[i].index(short.index(i))-order[i].index(d))
        assert order[inc].index(short.index(inc))<order[inc].index(d)
        assert order[dec].index(short.index(dec))>order[dec].index(d)
        h=high[s]
        before=[lcs(h[:r],high[inc]) for r in range(len(h)+1)]
        after=[lcs(h[r:],high[dec]) for r in range(len(h)+1)]
        diagonals=[[] for _ in range(7)]
        for j in range(4):
            stage=next(r for r,v in enumerate(after) if j<=3-v)
            for i in range(before[stage],4):
                diagonals[3+i-j].append((stage,i,j))
        keep=sorted(range(7),key=lambda a:(-len(diagonals[a]),a))[:f]
        labels={a:offset+i for i,a in enumerate(sorted(keep))}
        long=[labels[a] for a in sorted(keep) for _ in range(4)]
        faces[inc][d],faces[dec][d]=long,long[::-1]
        cells=sorted((r,i,j,labels[a]) for a in keep for r,i,j in diagonals[a])
        small=[]
        for stage in range(len(h)+1):
            if stage:
                small.append(int(h[stage-1]))
            small.extend(value for r,i,j,value in cells if r==stage)
        faces[s][d]=small
        offset+=f
    original=[[x for d in order[i] for x in faces[i][d]] for i in vertex]
    out=[w[:n] for w in original]
    assert all(len(w)==n and max(Counter(w).values())<=4 for w in out)
    assert set().union(*map(set,out))==set(range(q))
    pairs=[lcs(a,b) for a,b in combinations(out,2)]
    assert pairs==[bit_lcs(a,b) for a,b in combinations(out,2)]==[4]*6
    return dict(q=q,n=n,face_size=f,high=high,short=short,orders=order,
                raw_lengths=list(map(len,original)),words=out,pair_lcs=pairs)


if __name__=='__main__':
    for case in CASES:
        row=build(*case)
        print(json.dumps(row,separators=(',',':')))
