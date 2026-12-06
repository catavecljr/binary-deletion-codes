"""Low-private high incidence families, size capacities and row domains."""
from functools import lru_cache
from itertools import combinations_with_replacement, permutations, product
from bounds import CAPACITY, face_minimum, price, projections, rank
from private import RIGID


END=(0,4,7,11,14,16,20,22,26,29,31)


@lru_cache(None)
def allowed(e,a):
    g=sum(a)-8*e
    loss=16-g
    if min(a)<e or max(a)>4*e or g>CAPACITY[min(7,e)]:return False
    if sum((4*e-x)//4 for x in a)<3-loss:return False
    if (e,loss) in {(5,2),(6,1),(7,0)} and sorted(a)!=[g,4*e,4*e]:return False
    if e==8 and loss==0 and all(x%4 for x in a):return False
    # K new full edges may give the three rows degrees d_i iff each d_i<=K
    # and sum(d_i)<=2K. At q=9, any newly added edge rules out the unique
    # dense equality spectrum even when the extension only reaches 29.
    for k in range(11-e):
        target=END[e+k]+1-int(e+k==9 and k>0)
        need=[max(0,(target-y+3)//4) for y in a]
        if max(need)<=k and sum(need)<=2*k:return False
    return True


TRIPLES=tuple(product(range(1,5),repeat=3))


@lru_cache(maxsize=65536)
def eligible(col,target):
    x,y,z=col
    return sum(1<<i for i,v in enumerate(target) if x<=v[0] and y<=v[1] and z<=v[2])


@lru_cache(maxsize=65536)
def matches(pattern, target):
    if len(pattern)>len(target):return False
    masks=sorted([eligible(col,target) for col in pattern],key=int.bit_count)
    def visit(k,used):
        if k==len(masks):return True
        options=masks[k]&~used
        while options:
            bit=options&-options
            if visit(k+1,used|bit):return True
            options-=bit
        return False
    return visit(0,0)


@lru_cache(None)
def remainder_tests(public,bans):
    needed=set()
    for pattern in bans:
        for size in range(1<<len(pattern)):
            test=tuple(v for i,v in enumerate(pattern) if size>>i&1)
            if test in needed:continue
            rest=tuple(v for i,v in enumerate(pattern) if not (size>>i&1))
            if matches(rest,public):needed.add(test)
    minimal=[]
    for p in sorted(needed,key=lambda p:(len(p),sum(map(sum,p)),p)):
        if not any(matches(smaller,p) for smaller in minimal):minimal.append(p)
    return tuple(minimal)


@lru_cache(None)
def profiles(e,loss,slack):
    gain=16-loss
    kinds=sorted((sum(t)-8,rank(t)-4*(sum(t)-8),t) for t in TRIPLES if sum(t)>8 and rank(t)-4*(sum(t)-8)<=slack)
    out=[]
    def visit(start,m,left,fee,chosen):
        if not m:
            if left:return
            hs=tuple(sum(max(0,sum(c)-8-j) for c in chosen) for j in range(4))
            if any(h>(4-j)**2 for j,h in enumerate(hs)) or sum(sum(c)>=11 for c in chosen)>3:return
            delta=tuple(sum(4-c[j] for c in chosen) for j in range(3))
            out.append((tuple(sorted(chosen)),delta,hs))
            return
        for pos in range(start,len(kinds)):
            g,cost,col=kinds[pos]
            if g*m>left:break
            if cost<=fee and g+4*(m-1)>=left:
                visit(pos+int(g==4),m-1,left-g,fee-cost,chosen+(col,))
    visit(0,e,gain,slack,())
    return out


PERMS=tuple(permutations(range(3)))


THIN=tuple(sorted({tuple(sorted(tuple(int(c[i]) for i in p) for c in b.split())) for b in
                   ('444 444','244 424 444','444 344 414') for p in PERMS}))


@lru_cache(None)
def local(e,l,public):
    slack=4*l-sum(map(rank,public));assert slack>=0
    tests=remainder_tests(public,THIN)
    if (e,l) in RIGID:
        raw=set()
        for chosen in RIGID[e,l]:
            for weak in range(3):
                raw.add(tuple(sorted(tuple(int(c[0] if weak==i else c[1]) for i in range(3)) for c in chosen.split())))
        cand=[(p,tuple(sum(4-c[i] for c in p) for i in range(3))) for p in raw]
    elif slack<=2:
        cand=[(p,d) for p,d,_ in profiles(e,l,slack)]
    else:
        if not all(tests):return set()
        tot=4*e-16+l
        cand=[(None,(x,y,tot-x-y)) for x in range(min(3*e,tot)+1) for y in range(min(3*e,tot-x)+1) if 0<=tot-x-y<=3*e]
    subsets=[]
    for mask in range(1<<len(public)):
        vs=[v for i,v in enumerate(public) if mask>>i&1]
        subsets.append((e+len(vs),tuple(sum(v[i] for v in vs) for i in range(3))))
    out=set();valid={}
    for p,d in cand:
        if d in out:continue
        if d not in valid:
            n=tuple(4*e-x for x in d)
            valid[d]=all(allowed(ne,tuple(x+y for x,y in zip(n,inc))) for ne,inc in subsets)
        if not valid[d]:continue
        if p is not None:
            cs=p+public
            if sum(map(rank,cs))>64 or any(matches(t,p) for t in tests):continue
            if any(sum(max(0,sum(c)-8-j) for c in cs)>(4-j)**2 for j in range(4)):continue
        out.add(d)
    return out


@lru_cache(None)
def directed(e,l,pub):
    key,per=min((tuple(sorted(tuple(c[i] for i in p) for c in pub)),p) for p in PERMS)
    inv=tuple(per.index(i) for i in range(3))
    return {tuple(c[j] for j in inv) for c in local(e,l,key)}


def all_families(u):
    rem=16-price(u);group=[p for p in permutations(range(4)) if tuple(u[i] for i in p)==u]
    choices=sorted((price(v),v) for v in product(range(1,5),repeat=4) if sum(v)>=8 and price(v)<=rem)
    def go(start,budget,cols,g):
        if g>=1:
            key=tuple(sorted(cols))
            if all(key<=tuple(sorted(tuple(v[i] for i in p) for v in cols)) for p in group):yield (u,)+key
        for k in range(start,len(choices)):
            fee,v=choices[k]
            if fee>budget:break
            yield from go(k,budget-fee,cols+(v,),g+sum(v)-8)
    yield from go(0,rem,(),0)


@lru_cache(None)
def minima(block,ell):
    return next((e for e in range(15) if face_minimum(e,block)<=ell),99)


def charge_cases(high):
    h=len(high);projs=[tuple(sorted(t for t in p if min(t)>0)) for p in zip(*(projections(v) for v in high))]
    total=4+sum(sum(v)-8 for v in high)
    base=tuple((sum(map(rank,p))+3)//4 for p in projs);extra=total-sum(base)
    if extra<0:return
    highsums=tuple(sum(v[i] for v in high) for i in range(4));maxima=tuple((35-4*h+s)//4 for s in highsums)
    for a in range(extra+1):
        for b in range(extra+1-a):
            for c in range(extra+1-a-b):
                ell=tuple(x+y for x,y in zip(base,(a,b,c,extra-a-b-c)))
                zeros=sum(sum(v)==8 for v in high)
                # At most two total-eight labels survive the q=25 positive-part bound.
                for s in range(3-zeros):
                    budget_e=25-h-s
                    emin=tuple(minima(p,l) for p,l in zip(projs,ell))
                    if sum(emin)>budget_e or any(lo>hi for lo,hi in zip(emin,maxima)):continue
                    for sizes in product(*(range(lo,min(hi,budget_e-sum(emin)+lo)+1) for lo,hi in zip(emin,maxima))):
                        if sum(sizes)==budget_e:yield s,ell,sizes
