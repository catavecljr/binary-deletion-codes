"""All private spectra of the allowed ranks and all row-deficit layouts."""
from functools import lru_cache
from itertools import combinations_with_replacement, product
from h7_shapes import EDGES
from high_shapes import projections, rank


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


def weak_options(e,loss):
    total=4*e-16+loss
    return {t for a in range(min(3*e,total)+1) for b in range(min(3*e,total-a)+1)
            if 0<=(c:=total-a-b)<=3*e for t in [(a,b,c)]}


@lru_cache(None)
def local_options(public,e,loss,slack,bans):
    tests=remainder_tests(public,bans)
    public_charge=tuple(sum(max(0,sum(c)-8-j) for c in public) for j in range(4))
    result=set()
    for cols,delta,hs in profiles(e,loss,slack):
        if delta in result:continue
        if any(h+u>(4-j)**2 for j,(h,u) in enumerate(zip(hs,public_charge))):continue
        if any(matches(small,cols) for small in tests):continue
        result.add(delta)
    return result


def reachable(allopts,target):
    states={(0,0,0,0)}
    for face,opts in enumerate(allopts):
        enlarged=[t[:face]+(0,)+t[face:] for t in opts]
        if face==3:
            return any(tuple(t-x for t,x in zip(target,new)) in states for new in enlarged)
        following=set()
        for old in states:
            for new in enlarged:
                v=tuple(a+b for a,b in zip(old,new))
                if all(x<=t for x,t in zip(v,target)):following.add(v)
        states=following
        if not states:return False
    return target in states


def find_layouts(cols,base,bans,exact_extra):
    ell,emin,emax,slack=base
    sparse_room=18-sum(emin)
    faces=tuple(tuple(sorted(face)) for face in zip(*(projections(v) for v in cols)))
    @lru_cache(None)
    def options(i,e):
        if e>emin[i]+exact_extra:return weak_options(e,ell[i])
        return local_options(faces[i],e,ell[i],slack[i],bans)
    for inc in product(*(range(min(m+l,hi)-m+1) for m,l,hi in zip(emin,[sparse_room]*4,emax))):
        s=sparse_room-sum(inc)
        if s<0:continue
        e=tuple(m+x for m,x in zip(emin,inc))
        opts=[options(i,n) for i,n in enumerate(e)]
        if not all(opts):continue
        for spars in combinations_with_replacement(EDGES,s):
            target=tuple(4*(18-e[i]-s+sum(i in edge for edge in spars))+sum(c[i] for c in cols)-65 for i in range(4))
            if min(target)>=0 and reachable(opts,target):yield e,spars,target
