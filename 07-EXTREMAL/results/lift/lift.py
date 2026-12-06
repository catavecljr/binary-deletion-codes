"""Construct normalized extra words for m=3. All q constant words are implicit."""
from pathlib import Path
import sys,json
from itertools import combinations
from math import comb
from collections import Counter
from functools import cache
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'structure'))
from construct import glue,pad,short_roles,square

@cache
def lookup(b):
    paths={(0,)*b:()}
    for T in combinations(range(b),3):
        for v,P in list(paths.items()):
            u=tuple((x-int(i in T))%3 for i,x in enumerate(v))
            if u not in paths or len(P)+1<len(paths[u]):
                paths[u]=P+(T,)
    return paths

def switches(target):
    k=len(target)
    if k==4:return set(lookup(4)[tuple(target)])
    r=list(target)
    assert sum(r)%3==0
    start=0
    out=set()
    while start<k:
        b=5 if k-start>7 else k-start
        if start+b==k:
            v=tuple(r[start:])
        else:
            v=tuple(r[start:start+3])+((-sum(r[start:start+3]))%3,0)
        for T in lookup(b)[v]:
            S=tuple(start+i for i in T)
            assert S not in out
            out.add(S)
            for i in S:r[i]=(r[i]+1)%3
        start+=b if start+b==k else 3
    assert not any(r)
    return out

def make(k,q):
    if k<4 or q<k:raise ValueError('need q>=k>=4')
    n,rem=divmod(6*q+9*comb(k,3),k)
    target=[n]*k
    target[0]+=rem
    flip=switches([x%3 for x in target])
    big=[list(map(int,w)) for w in ('55443602150777466','11100022236444755533','76663337452722000111')]
    a,b,c=square(3,5)
    base=[c,a,b]
    pieces=[((v,*sorted(set(T)-{v})),big if T in flip else base)
            for T,v in short_roles(k).items()]
    w,e=glue(k,pieces)
    assert all((x-len(u))%3==0 for x,u in zip(target,w))
    if q>=5*comb(k,3)+12*k:
        d=[(x-len(u))//3 for x,u in zip(target,w)]
        # Only ceilings to common n are needed. Surplus may be spread by pad.
        assert min(d)>=0 and sum(d)==2*(q-e)
        assert max(max(0,(n-len(u)+2)//3) for u in w)<=q-e
    out=pad(w,e,3,q,n)
    out['switches']=sorted(flip)
    return out

def check(r):
    q,k,n,w=[r[s] for s in ('q','k','n','extra_words')]
    assert len(w)==k and n==(6*q+9*comb(k,3))//k and n>3
    for a in w:
        assert len(a)==n and min(a)>=0 and max(a)<q and max(Counter(a).values())<=3
    for a,b in combinations(w,2):
        pos={}
        for i,x in enumerate(a):pos[x]=pos.get(x,0)|(1<<i)
        s=0
        for x in b:
            v=s|pos.get(x,0)
            s=v&~(v-(2*s+1))
        assert s.bit_count()<=3

def test():
    sizes={b:(len(lookup(b)),max(map(len,lookup(b).values()))) for b in range(4,8)}
    assert all(sizes[b][0]==3**(b-1) and sizes[b][1]<=4 for b in range(5,8))
    count=0
    for k in range(4,61):
        for q in range(5*comb(k,3)+12*k,5*comb(k,3)+13*k):
            n,r=divmod(6*q+9*comb(k,3),k)
            S=switches([(n+r)%3]+[n%3]*(k-1))
            d=Counter(i for T in S for i in T)
            assert len(S)<=2*k and max(d.values(),default=0)<=8
            assert all((-d[i]-n-(r if i==0 else 0))%3==0 for i in range(k))
            if k<=12:
                check(make(k,q))
                count+=1
    return dict(window_states_and_max_switches=sizes,full_word_checks=count,
                range='one k-wide interval at Q for k=4..12, residues alone through k=60')

if __name__=='__main__':
    if not __debug__:raise SystemExit('enable assertions')
    if len(sys.argv)==1:out=test()
    else:
        out=make(*map(int,sys.argv[1:]))
        check(out)
    print(json.dumps(out,indent=2 if len(sys.argv)==1 else None))


