"""Numerical three-face restrictions and the two low-column graph generators."""
from collections import Counter
from functools import lru_cache
from itertools import combinations_with_replacement,product
from bounds import CAPACITY,projections,rank
from six_shapes import EDGE,NORMAL,ROWS,local

END=(0,4,7,11,14,16,20,22,26,29,31)


@lru_cache(None)
def allowed(e,a):
    g=sum(a)-8*e
    if min(a)<e or max(a)>4*e or g>CAPACITY[min(7,e)]:return False
    # K new full edges may give the three rows degrees d_i iff each d_i<=K
    # and sum(d_i)<=2K. Truncate all rows to the first impossible length.
    for k in range(11-e):
        target=END[e+k]+1
        need=[max(0,(target-y+3)//4) for y in a]
        if max(need)<=k and sum(need)<=2*k:return False
    return True


@lru_cache(None)
def subsets(e,pub):
    values={(e,(0,0,0))}
    for c in pub:
        values|={(n+1,tuple(x+y for x,y in zip(v,c))) for n,v in values}
    return values


@lru_cache(None)
def lengths(n,v):return allowed(n,tuple(sorted(v)))


@lru_cache(None)
def menu(public,e,ell):
    g=16-ell;sur=g-2*e;fee=4*ell-sum(map(rank,public))
    axes=Counter(c.index(min(c)) for c in public if c.count(4)==2)
    heat=sum(sum(c)>=11 for c in public)
    ineq=[0,0,0];fixed=None
    if sur>=3:
        if any(c==(4,4,4) for c in public) or heat>1:return ()
        if sur>4:return ()
        if sur==4:
            if heat or len(axes)>1 or e<3:return ()
            fixed={tuple(4*e-g if j==w else 0 for j in range(3)) for w in axes or range(3)}
        else:
            if len(axes)>1:
                if heat:return ()
                majority=[w for w in range(3) if sum(n for j,n in axes.items() if j!=w)<=1]
                if not majority:return ()
                if len(majority)==1:
                    w=majority[0];ineq[w]=2+2*max(0,e-3-fee)
            if e>=4:
                for w,n in axes.items():
                    if n>=2:ineq[w]=max(2,ineq[w])
    out=[]
    for d in local(public,e,ell):
        if fixed is not None and d not in fixed:continue
        if any(x<lo for x,lo in zip(d,ineq)):continue
        base=tuple(4*e-x for x in d)
        if all(lengths(n,tuple(x+y for x,y in zip(base,v))) for n,v in subsets(e,public)):
            out.append(d)
    return tuple(out)


def feasible(pools,target):
    opts=[]
    for i,face in enumerate(pools):
        ds=[d[:i]+(0,)+d[i:] for d in face if all(x<=cap for x,cap in zip(d,target[:i]+target[i+1:]))]
        if not ds:return False
        opts.append(ds)
    a,b,c,d=sorted(opts,key=len)
    left={tuple(x+y for x,y in zip(u,v)) for u,v in product(a,d)}
    return any(tuple(t-x-y for t,x,y in zip(target,u,v)) in left for u,v in product(b,c))


def families(low):
    st=[p for p in ROWS if tuple(low[i] for i in p)==low]
    orders=[tuple(EDGE.index(tuple(sorted((p[i],p[j])))) for i,j in EDGE) for p in st]
    for seq in combinations_with_replacement(range(6),6):
        counts=tuple(seq.count(i) for i in range(6))
        if any(tuple(counts[i] for i in idx)<counts for idx in orders):continue
        cs=(low,)+tuple(NORMAL[k] for k in seq)
        yield cs


def cases(cs):
    P=tuple(tuple(sorted(c for c in face if min(c))) for face in zip(*(projections(v) for v in cs)))
    H=tuple(map(sum,zip(*cs)));ell=tuple((sum(map(rank,f))+3)//4 for f in P)
    if sum(ell)!=16:return
    assert all(0<=4*x-sum(map(rank,p))<=1 for x,p in zip(ell,P))
    dom=[[e for e in range((7+H[i])//4+1) if local(P[i],e,ell[i],True)] for i in range(4)]
    for e in product(*dom):
        s=18-sum(e)
        if s in (0,1):yield P,H,ell,e,s
