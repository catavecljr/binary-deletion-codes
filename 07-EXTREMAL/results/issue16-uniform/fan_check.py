"""Read the ten explicit words without importing any routine from the constructor."""
from collections import Counter
from hashlib import sha256
from itertools import combinations
import json
from math import comb
from pathlib import Path
import sys


def common_length(left,right):
    shared=set(left)&set(right)
    a=[x for x in left if x in shared]
    b=[x for x in right if x in shared]
    prior=[0]*(len(b)+1)
    for symbol in a:
        row=[0]
        for j,other in enumerate(b,1):
            row.append(prior[j-1]+1 if symbol==other else max(prior[j],row[-1]))
        prior=row
    return prior[-1]


def verify(path):
    raw=path.read_bytes()
    data=json.loads(raw)
    rows=data['rows']
    k,q=data['k'],data['q']
    lengths=[len(w) for w in rows]
    assert (k,q)==(10,816) and len(rows)==k
    assert set().union(*map(set,rows))==set(range(q))
    assert all(max(Counter(w).values())<=4 for w in rows)
    pairs=[(a,b,common_length(rows[a],rows[b])) for a,b in combinations(range(k),2)]
    assert all(n==4 for _,_,n in pairs)
    s=q-7*comb(k,3)
    loss=8*q+16*comb(k,3)-sum(lengths)
    price=sum((-n)%4 for n in lengths)
    assert (s,loss,price)==(-24,8,8)
    assert 4*s+7*loss==-40 and 4*s+13*loss==price
    return dict(q=q,k=k,lengths=lengths,pairs=pairs,s=s,loss=loss,quarter_price=price,sha256=sha256(raw).hexdigest())


if __name__=='__main__':
    print(json.dumps(verify(Path(sys.argv[1]))))
