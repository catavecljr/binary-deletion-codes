"""Rebuild overlapping quartets via quadratic interpolation; check every pair by strict LIS."""
from collections import Counter,defaultdict
from fractions import Fraction
from itertools import combinations
from math import comb,prod
import argparse
import json

from earlier import assign_shorts,square
from four_block import WORDS_25,lcs_lis


def curve_from_roots(i,j,h):
    # X^3-(X-i)(X-j)(X-h)
    return (i+j+h,-(i*j+j*h+h*i),i*j*h)


def evaluate(q,x):
    a,b,c=q
    return (a*x+b)*x+c


def geometry(k):
    assert k>=10 and k%2==0
    points,quartets=[],[]
    if k%3:
        v=k//2
        number={}
        for i in range(v):
            for step in (1,2):
                j=(i+step)%v
                a,b=2**i,2**j
                number[i,j]=len(points)
                points.append((-(a+b),-a*b))
        for i in range(v):
            quartets.append((number[(i-1)%v,i],number[(i-2)%v,i],
                             number[i,(i+1)%v],number[i,(i+2)%v]))
        quotas=[comb(k-1,2)//3]*k
    else:
        v=k//3
        points=[(i,i**3) for i in range(v)]
        curves=[]
        for i in range(v):
            j,h=(i+1)%v,(i+2)%v
            curves.append((curve_from_roots(i,j,h),[i,None,j,h]))
        for i in range(v//2):
            j=i+v//2
            curves.append((curve_from_roots(i,j,-1),[None,None,i,j]))
        candidate=v
        for q,group in curves:
            for idx,x in enumerate(group):
                if x is not None:
                    continue
                while any(other!=q and evaluate(other,candidate)==evaluate(q,candidate)
                          for other,_ in curves):
                    candidate+=1
                group[idx]=len(points)
                points.append((candidate,evaluate(q,candidate)))
                candidate+=1
            quartets.append(tuple(group))
        d=comb(k-1,2)
        quotas=[(d-4)//3]*v+[(d+2)//3]*(2*v)
    assert len(points)==k and len({x for x,_ in points})==k and len(quartets)==k//2
    return points,quartets,quotas


def interpolate(p,r,s):
    (x,u),(y,v),(z,w)=p,r,s
    slope=Fraction(v-u,y-x)
    a=(Fraction(w-v,z-y)-slope)/(z-x)
    b=slope-a*(x+y)
    return (a,b,u-(a*x+b)*x)


def plan(k):
    points,quartets,quotas=geometry(k)
    forced={}
    for group in quartets:
        for f,c in zip(combinations(group,3),(group[0],group[1],group[0],group[1])):
            f=tuple(sorted(f))
            assert f not in forced
            forced[f]=c
    assert len(forced)==4*len(quartets) and sum(quotas)==comb(k,3)
    chosen=assign_shorts(k,forced,quotas)
    return points,quartets,chosen


def construct(k,word_path=None):
    points,quartets,chosen=plan(k)
    return assemble(points,quartets,chosen,{},set(),[],24*comb(k-1,2)-13,7*comb(k,3)-3*k//2,word_path)


def assemble(points,quartets,chosen,splits,deleted,edges,n,expected_q,word_path=None):
    k=len(points)
    groups=defaultdict(list)
    for face in combinations(range(k),3):
        q=interpolate(*(points[i] for i in face))
        groups[q].append(face)
    marked={interpolate(*(points[i] for i in group[:3])):group for group in quartets}
    assert len(marked)==len(quartets)
    rowparts=[[] for _ in points]
    offset=0
    for q,faces in groups.items():
        if q in marked:
            group=marked[q]
            assert set(faces)=={tuple(sorted(f)) for f in combinations(group,3)}
            local={i:[offset+int(c,36) for c in word] for i,word in zip(group,WORDS_25)}
            offset+=25
        else:
            pieces=defaultdict(list)
            for f in faces:
                c=chosen[f]
                if f in splits:
                    a,b,c,x=splits[f]
                else:
                    a,b=(i for i in f if i!=c)
                    x=0
                for i,word in zip((a,b,c),square(x)):
                    if f in deleted:
                        word=[e-1 for e in word if e]
                    key=prod(i-j for j in f if j!=i)
                    pieces[i].append((key,f,[offset+e for e in word]))
                offset+=7+bool(x)-(f in deleted)
            local={i:[c for _,_,v in sorted(p) for c in v] for i,p in pieces.items()}
        for i,word in local.items():
            key=2*q[0]*points[i][0]+q[1]
            rowparts[i].append((key,q,word))
    rows=[[c for _,_,v in sorted(p) for c in v] for p in rowparts]
    for i,j in edges:
        assert i<j
        rows[i][:0]=[offset]*4
        rows[j].extend([offset]*4)
        offset+=1
    assert offset==expected_q and min(map(len,rows))==n
    rows=[row[:n] for row in rows]
    assert all(max(Counter(row).values())<=4 for row in rows)
    lcs=Counter(lcs_lis(a,b) for a,b in combinations(rows,2))
    assert max(lcs)<=4
    if word_path is not None:
        import gzip
        with gzip.open(word_path,'wt',encoding='ascii') as file:
            for word in rows:
                print(json.dumps(word,separators=(',',':')),file=file)
    return dict(k=k,q=offset,n=n,groups=len(groups),quartets=len(quartets),lcs=dict(sorted(lcs.items())))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('k',type=int,nargs='*',default=[10,12,14,16,18])
    print(json.dumps([construct(k) for k in parser.parse_args().k]))
