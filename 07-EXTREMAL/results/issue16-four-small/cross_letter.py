"""Append one four-support letter by placing it in a different short face in every row."""

from collections import Counter
from itertools import combinations
import json
from four_frontier import lcs


ORDERS=((1,2,3),(0,3,2),(3,0,1),(2,1,0))
SHORT=(1,2,3,0)


def quartet(f, copies):
    if not 1<=f<=7 or not 1<=copies<=4:
        raise ValueError('unsupported f or inserted multiplicity')
    # At stage r, increasing tails have only rows r..3 and decreasing prefixes
    # only columns 0..3-copies+r. Diagonals d < copies-3 cannot be used.
    keep=sorted(range(-3,4),key=lambda d:(d<copies-3,abs(d),-d))[:f]
    labels={d:c for c,d in enumerate(sorted(keep))}
    x=4*f
    rows=[{} for _ in range(4)]
    for d in range(4):
        s=SHORT[d]
        inc,dec=sorted(set(range(4))-{d,s},key=lambda i:ORDERS[i].index(SHORT.index(i))-ORDERS[i].index(d))
        assert ORDERS[inc].index(SHORT.index(inc))<ORDERS[inc].index(d)
        assert ORDERS[dec].index(SHORT.index(dec))>ORDERS[dec].index(d)
        long=tuple(d*f+c for c in range(f) for _ in range(4))
        rows[inc][d]=long
        rows[dec][d]=long[::-1]
        cells=[(i,j,d*f+labels[i-j]) for i in range(4) for j in range(4)
               if i-j in labels and i-j>=copies-3]
        short=[]
        for r in range(copies+1):
            if r:
                short.append(x)
            for i,j,a in cells:
                if max(0,copies+j-3)==r:
                    assert i>=r and j<=3-copies+r
                    short.append(a)
        rows[s][d]=short
    words=[[a for d in ORDERS[i] for a in rows[i][d]] for i in range(4)]
    for i,j in combinations(range(4),2):
        faces=sorted(set(range(4))-{i,j})
        first,second=faces
        assert (ORDERS[i].index(first)-ORDERS[i].index(second))*(ORDERS[j].index(first)-ORDERS[j].index(second))<0
    n=8*f+sum(4-abs(d) for d in keep if d>=copies-3)+copies
    values=[lcs(a,b) for a,b in combinations(words,2)]
    assert set().union(*map(set,words))==set(range(x+1))
    assert all(len(w)==n and max(Counter(w).values())==4 for w in words) and values==[4]*6
    return {'q':x+1,'n':n,'base':f,'new_letter_multiplicity':copies,'words':words,'pair_lcs':values}


if __name__=='__main__':
    for f in range(1,7):
        print(json.dumps(quartet(f,(3,3,2,2,1,1)[f-1]),separators=(',',':')))
