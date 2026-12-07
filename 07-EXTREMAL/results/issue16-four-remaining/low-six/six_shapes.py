"""All six-high orbits, exceptional positive-cost private columns and full sparse edges."""
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, permutations, product
from bounds import face_minimum, price, projections, rank


ROWS=tuple(permutations(range(4)))


EDGE=tuple(combinations(range(4),2))


NORMAL=tuple(tuple(4 if i in pair else 1 for i in range(4)) for pair in EDGE)


def relabel(cols,p):return tuple(sorted(tuple(c[i] for i in p) for c in cols))


def specials():
    other=[tuple(v) for v in combinations_with_replacement(range(1,5),4) if price(v) in (4,5,6)]
    yield ()
    for v in other:yield (v,)
    pairs=set()
    for a,b in combinations_with_replacement((v for v in other if price(v)==4),2):
        for oriented in set(permutations(b)):
            pairs.add(min(relabel((a,oriented),p) for p in ROWS))
    yield from sorted(pairs)


def all_high():
    for extra in specials():
        stab=[p for p in ROWS if relabel(extra,p)==extra]
        order=[tuple(EDGE.index(tuple(sorted((p[i],p[j])))) for i,j in EDGE) for p in stab]
        for chosen in combinations_with_replacement(range(6),6-len(extra)):
            counts=tuple(chosen.count(k) for k in range(6))
            if any(tuple(counts[i] for i in idx)<counts for idx in order):continue
            yield extra,tuple(NORMAL[k] for k in chosen)+extra


@lru_cache(None)
def parts(e,gain):
    return tuple(v for v in combinations_with_replacement(range(1,5),e)
                 if sum(v)==gain and v.count(4)<=1 and sum(x>=3 for x in v)<=3)


@lru_cache(None)
def assign(weights):
    out={(0,0,0)}
    for v in weights:
        out={t[:i]+(t[i]+v,)+t[i+1:] for t in out for i in range(3)}
    return out


@lru_cache(None)
def directions(public,e,ell):
    if face_minimum(e,public)>ell:return ()
    high_cost=[sum(max(0,sum(c)-8-j) for c in public) for j in range(4)]
    public_heavy=sum(sum(c)>=11 for c in public)
    weak=[(min(c),c.index(min(c))) for c in public if sorted(c)[1:]==[4,4] and min(c)<4]
    full=public.count((4,4,4));out=set()
    for rs in parts(e,16-ell):
        if full+rs.count(4)>1 or public_heavy+sum(r>=3 for r in rs)>3:continue
        if any(k+sum(max(0,r-j) for r in rs)>(4-j)**2 for j,k in enumerate(high_cost)):continue
        if 4 not in rs and not full:
            out.update(assign(tuple(4-r for r in rs if r<4)));continue
        threshold=1 if 3 in rs or any(r==3 for r,i in weak) else 2
        forced={i for r,i in weak if r>=threshold}
        if len(forced)>1:continue
        charge=sum(4-r for r in rs if threshold<=r<4)
        free=tuple(4-r for r in rs if r<threshold)
        for i in forced or range(3):
            for t in assign(free):out.add(t[:i]+(t[i]+charge,)+t[i+1:])
    return tuple(sorted(out))


EDGES = EDGE


EXTRAS=tuple(sorted((fee,v) for fee,typ in ((1,(3,3,4)),(2,(2,3,4)),(3,(1,3,4)),(4,(2,2,4))) for v in set(permutations(typ))))


@lru_cache(None)
def allowed_extras(budget):
    groups=[()]
    def go(start,rest,parts):
        for j in range(start,len(EXTRAS)):
            cost,v=EXTRAS[j]
            if cost>rest:break
            nxt=parts+(v,);groups.append(nxt);go(j,rest-cost,nxt)
    go(0,budget,())
    return groups


@lru_cache(None)
def local(public,e,ell,only_existence=False):
    if face_minimum(e,public)>ell:return ()
    fee=4*ell-sum(map(rank,public));assert 0<=fee<=4
    out=set()
    for extra in allowed_extras(fee):
        if len(extra)>e:continue
        m=e-len(extra);l=ell+sum(sum(x)-8 for x in extra)
        opts=directions(tuple(sorted(public+extra)),m,l)
        if not opts:continue
        if only_existence:return (True,)
        fixed=tuple(sum(4-x[i] for x in extra) for i in range(3))
        out.update(tuple(a+b for a,b in zip(fixed,d)) for d in opts)
    return tuple(sorted(out))


def losses(high):
    P=tuple(tuple(sorted(s)) for s in zip(*(projections(v) for v in high)))
    H=tuple(map(sum,zip(*high)));r=tuple(sum(map(rank,s)) for s in P)
    total=4+sum(sum(v)-8 for v in high)
    ell=tuple((x+3)//4 for x in r);extra=total-sum(ell)
    if extra<0:return
    assert extra<=1
    if extra:
        for i in range(4):yield ell[:i]+(ell[i]+1,)+ell[i+1:],P,H
    else:yield ell,P,H


def size_cases(high):
    for ell,P,H in losses(high):
        possible=[]
        for i in range(4):
            bound=(11+H[i])//4
            possible.append([e for e in range(bound+1) if local(P[i],e,ell[i],True)])
        for e in product(*possible):
            s=19-sum(e)
            if s>=0:yield e,s,ell,P,H


def row_cases(e,s,ell,P,H):
    lower=tuple(4*(19-e[i]-s)+H[i]-65 for i in range(4));upper=tuple(t+4*s for t in lower)
    if min(upper)<0:return
    ds=[]
    for i in range(4):
        row={d[:i]+(0,)+d[i:] for d in local(P[i],e[i],ell[i])}
        ds.append({x for x in row if all(z<=lim for z,lim in zip(x,upper))})
    if not all(ds):return
    a,b,c,d=sorted(ds,key=len)
    left={tuple(x+y for x,y in zip(i,j)) for i,j in product(a,d)}
    right={tuple(x+y for x,y in zip(i,j)) for i,j in product(b,c)}
    if len(left)>len(right):left,right=right,left
    for m in product(range(s+1),repeat=4):
        if sum(m)!=2*s:continue
        target=tuple(x+4*y for x,y in zip(lower,m))
        if min(target)>=0 and any(tuple(t-x for t,x in zip(target,v)) in right for v in left):yield m
