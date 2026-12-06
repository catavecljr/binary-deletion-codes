from itertools import combinations_with_replacement as cwr,permutations,combinations,product


from functools import cache
T=list(combinations(range(4),3));P={(1,1,1):1,(1,1,2):1,(1,1,3):1,(1,2,2):2,(1,2,3):2,(1,3,3):3,(2,2,2):4,(2,2,3):4,(2,3,3):6,(3,3,3):9}
H=[(1,1,1,3),(1,1,2,2),(1,1,2,3),(1,1,3,3),(1,2,2,3),(1,2,3,3),(1,3,3,3)]
perms=list(permutations(range(4)))
@cache
def pp(v):return tuple(P[tuple(sorted(v[i] for i in t))] for t in T)
@cache
def arr(v):return tuple(sorted(set(permutations(v))))
lower=lambda v:sum(pp(v))-3*(sum(v)-6)
@cache
def canonical(l):return min(tuple(sorted(tuple(v[i] for i in pi) for v in l)) for pi in perms)
kept=[];base={}
for h in range(1,4):
    for shapes in cwr(H,h):
        B=6-sum(map(lower,shapes));
        if B<0:continue
        for vs in product(*map(arr,shapes)):
            shape=canonical(tuple(sorted(vs)))
            if shape in base:continue
            lo=[sum(x) for x in zip(*(pp(v) for v in shape))]; minr=tuple(-x%3 for x in lo); base[shape]=sum(minr)<=B
            if sum(minr)<=B:kept.append((shape,minr,B-sum(minr),[(27-a-b)//3 for a,b in zip(lo,minr)]))
print(len(base),len(kept));print(*kept,sep='\n')
for V,r,rest,z in kept:
    print(V,[a+sum(sum(v[i] for i in t)-6 for v in V) for a,t in zip(z,T)])

assert sum(bool(x) for x in base.values())==len(kept)==7 and len(base)==36
assert all(rest==0 for _,_,rest,_ in kept)
