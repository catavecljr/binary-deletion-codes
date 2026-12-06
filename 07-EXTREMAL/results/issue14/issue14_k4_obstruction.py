"""Finite necessary conditions for the k=4,q=19 equality case."""
from functools import cache
from itertools import combinations, combinations_with_replacement, permutations, product
from local_audit import rank_matrices_cached, tight_tiles

P=((0,1),(0,2),(1,2))
each=list(product(range(3),repeat=3))
@cache
def M(a,b):
    return [tuple(x+1 for row in m for x in row) for m in rank_matrices_cached(a,b)]
@cache
def raw(v,cap):
    a,b,c=v; store=set()
    for Y in M(a,c):
        for Z in M(b,c):
            slab=[sum({1<<(3*(Y[i*c+k]-1)+Z[j*c+k]-1) for k in range(c)}) for i,j in product(range(a),range(b))]
            for X in M(a,b):
                m=0
                for x,s in zip(X,slab):m|=s<<(9*(x-1))
                if m.bit_count()<=cap:store.add(m)
    return store
@cache
def tiles(v):
    base=tuple(sorted(v,reverse=True)); pi=next(p for p in permutations(range(3)) if tuple(base[i] for i in p)==v); co=[P.index(tuple(sorted((pi[i],pi[j])))) for i,j in P]; bits=[1<<(9*t[co[0]]+3*t[co[1]]+t[co[2]]) for t in each]; ans={}
    for m in raw(base,3*(sum(base)-6)+3):ans[sum(b for i,b in enumerate(bits) if m>>i&1)]=None
    return ans
@cache
def group(v,size):
    modes=[m for m in tiles(v) if m.bit_count()==size]; ind=[sum(1<<i for i,m in enumerate(modes) if m>>b&1) for b in range(27)];return modes,ind

def packs(vs,sz):
    pools=sorted([(len(group(v,z)[0]),v,z) for v,z in zip(vs,sz)]); vvec=[v for n,v,z in pools];ids=[(1<<n)-1 for n,v,z in pools];S=[group(v,z) for _,v,z in pools]
    def visit(i,avail,prefix):
        if i==4:yield tuple(zip(vvec,prefix));return
        opts=avail[0]
        while opts:
            hit=opts&-opts;opts^=hit;r=hit.bit_length()-1;m=S[i][0][r];new=[]
            for idset,(_,bad) in zip(avail[1:],S[i+1:]):
                overlap=m
                while overlap and idset:
                    h=overlap&-overlap;overlap^=h;idset &= ~bad[h.bit_length()-1]
                if not idset: break
                new.append(idset)
            else:yield from visit(i+1,new,prefix+[m])
    yield from visit(0,ids,[])

allvs=[v for v in product((1,2,3),repeat=3) if sum(v)>=7]; checked={}
for target in ((10,10,12),(10,11,11)):
    count=0; tested=0
    for vs in combinations_with_replacement(allvs,4):
        if tuple(map(sum,zip(*vs)))!=target or vs.count((3,3,3))>1:continue
        count+=1
        ranges=[range(3*(sum(v)-6),3*(sum(v)-6)+4) for v in vs]
        for sz in product(*ranges):
            if sum(sz)>27:continue
            tested+=1
            z=next(packs(vs,sz),None)
            if z:
                raise AssertionError((target,z))
    print('four-letter target',target,'profiles',count,'size options',tested,'disjoint packs',0)

# When all supports are <=3, only tight three-word cores on 5 or 6 letters can occur.
# Reading the greatest remaining cell ensures every exhaustive covering uses one of the branches.
opts=[(m,tuple(a or 3 for a in v)) for m,v in tight_tiles()]; buckets=[[] for _ in range(27)]
for m,v in opts:buckets[m.bit_length()-1].append((m,v))
@cache
def covers(board,remaining):
    if not board:return {(0,0,0,0)}
    if not remaining:return set()
    return {(e+1,x+a,y+b,z+c) for m,(a,b,c) in buckets[board.bit_length()-1] if board&m==m
            for e,x,y,z in covers(board^m,remaining-1)}
full={e:sorted({tuple(sorted((x,y,z))) for n,x,y,z in covers(2**27-1,6) if n==e}) for e in (5,6)}
print('tight length profiles',full)
from itertools import product, permutations, combinations_with_replacement as cwr, combinations
from collections import Counter
from functools import cache
T=list(combinations(range(4),3)); n=37
@cache
def shapes(e,z):
    if z==9:return full[e]
    return [v for v in cwr(range(e,3*e+1),3) if sum(v)==6*e+z]
@cache
def local_perms(v):return list(set(permutations(v)))

def feasible(es,zs,ls):
  r=19-sum(es)
  for vals in product(*(local_perms(v) for v in ls)):
    w=[0]*4
    for t,v in zip(T,vals):
        for i,x in zip(t,v): w[i]+=x
    d=[max(0,(n-x+2)//3) for x in w]
    if max(d)<=r and sum(d)<=2*r:return True
  return False
candidates=set()
for es in cwr(range(3,7),4):
 if sum(es)>19:continue
 for zs in product((7,8,9),repeat=4):
    if sum(zs)<34 or any((z==9 and e<5) or (z==8 and e<4) for e,z in zip(es,zs)):continue
    for ls in product(*(shapes(e,z) for e,z in zip(es,zs))):
        if feasible(es,zs,ls): candidates.add(tuple(sorted((e,z,tuple(v)) for e,z,v in zip(es,zs,ls) if z<9)))
for t in sorted(candidates):print(t)

assert len(candidates)==6 and all(any(v in [(10,10,12),(10,11,11)] for e,z,v in pattern) for pattern in candidates)
# Exact lower envelopes for all triple types improve the original median estimate for 222.
lower={v:min(m.bit_count() for m in raw(v[::-1],27)) for v in cwr((1,2,3),3)}
print('local minimum sizes',lower)
hi={}
for f in cwr((1,2,3),4):
    costs=[lower[t] for t in combinations(f,3)]
    D=sum(costs)-3*(sum(f)-6)
    if D<=6:hi[f]=D
print('remaining high-support profiles with marginal deficit <=6',hi)
assert len(hi)==7
