"""Integer certificates for the three-times-defect bound and thirteen exact strips."""
from collections import Counter
from itertools import combinations,combinations_with_replacement
from math import comb
import json
from projected_price import rank


TYPES={
(13,12):((0,0,8),(0,3,2),(4,2,3)),(13,13):((1,1,13),),
(13,17):((1,0,7),(1,3,5),(5,2,1)),(13,20):((0,1,4),(0,4,4),(4,0,5)),
(13,24):((0,0,3),(0,3,4),(4,2,6)),(13,25):((1,1,5),(1,4,5),(5,0,3)),
(39,8):((0,0,29),(0,3,4),(4,2,6)),(39,13):((1,0,26),(1,3,13)),
(39,16):((0,1,20),(0,4,7),(4,0,12)),(39,20):((0,0,14),(0,3,10),(4,2,15)),
(39,21):((1,1,23),(1,4,10),(5,0,6)),(39,24):((0,2,17),(0,5,4),(4,1,18)),
(39,25):((1,0,11),(1,3,19),(5,2,9)),
}


def stability():
    tight=[]
    for h in range(4,7):
        for f in combinations_with_replacement(range(1,5),h):
            p=sum(rank(t) for t in combinations(f,3))
            assert p>=6*sum(f)-50
            if p==6*sum(f)-50:
                tight.append(''.join(map(str,f)))
    assert tight==['1144','1244','1344','1444']
    return tight


def check(m,j,types):
    E=m*j//13
    d=2*E+1
    if m==13 and d%3==0:
        d+=1
    k=2*m*d
    h=comb(k-1,2)
    seq=[(a,b) for a,b,v in types for _ in range(v)]
    assert len(seq)==m and sum(a for a,b in seq)==sum(b for a,b in seq)==E
    assert all((4*h+j-5*a-8*b)%12==0 for a,b in seq)
    quotas=[(4*h+j-5*a-8*b)//12 for a,b in seq]
    assert 2*d*sum(quotas)==comb(k,3) and all(abs(3*t-h)<=24 for t in quotas)
    assert all(2*a<=10 and a+3*b<=20 for a,b in seq)
    out=[i for i,(a,b) in enumerate(seq) for _ in range(a)]
    inc=[i for i,(a,b) in enumerate(seq) for _ in range(b)]
    edges=set()
    to,fr=Counter(),Counter()
    for shift,(i,jj) in enumerate(zip(out,inc),1):
        for r in range(d):
            x,y=(i,r),(jj,(r+shift)%d)
            assert x!=y and (x,y) not in edges and (y,x) not in edges
            edges.add((x,y))
            to[y]+=1
            fr[x]+=1
    for i,(a,b) in enumerate(seq):
        assert all((fr[i,r],to[i,r])==(a,b) for r in range(d))
    assert 26*len(edges)==j*k
    q=7*comb(k,3)-3*len(edges)
    assert 25*(q-7*comb(k,3)) < -3*(j-1)*k
    return dict(m=m,j=j,d=d,k=k,directed_edges=len(edges),q=q,n=24*h-j)


if __name__=='__main__':
    print(json.dumps(dict(stability_tight=stability(),strips=[check(m,j,t) for (m,j),t in TYPES.items()])))
