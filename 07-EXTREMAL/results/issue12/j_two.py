from itertools import product,permutations,combinations
from functools import lru_cache
V=range(4)
R={v:tuple(x for x in V if x!=v) for v in V}
@lru_cache(None)
def extend_row(full,za,zf,da):
 counts=[2 if j in full else 0 if j in V else da for j in range(6)]
 z={j:(za[p],zf[p]) for p,j in enumerate(full)}
 def prefix(w,left):
  if not any(left):yield w;return
  for x,count in enumerate(left):
   if not count:continue
   if x in (4,5) and any(2-left[j]!=z[j][x-4]+1 for j in full):continue
   if x in full and any((left[y]!=0 and 2-left[x]>=z[x][y-4]+1) for y in (4,5)):continue
   new=left[:];new[x]-=1;yield from prefix(w+(x,),new)
 # A,F must stay in prescribed relative zones w.r.t all three full letters.
 return tuple(prefix((),counts))
@lru_cache(None)
def mask(w):
 return sum(1<<(a*36+b*6+c) for a,b,c in set(combinations(w,3)))
def configs():
 z=list(permutations((-1,0,1)))
 for config in product(z,repeat=4):
  Z=[dict(zip(R[j],c)) for j,c in enumerate(config)]
  if any(Z[j][i]==0 for j in (2,3) for i in (0,1)):continue
  yield tuple(tuple(Z[j][i]for j in R[i]) for i in V)

def candidates():
 zs=list(configs()); print('zone configurations',len(zs),flush=True)
 for ia,a in enumerate(zs):
  for b in zs[ia:]:
   rows=[extend_row(R[i],a[i],b[i],2 if i<2 else 1)for i in V]
   if any(not r for r in rows):continue
   order=sorted(V,key=lambda i:len(rows[i]));chosen=[None]*4
   def back(k):
    if k==4:yield tuple(chosen);return
    i=order[k]
    for w in rows[i]:
     if all(not mask(w)&mask(chosen[j]) for j in order[:k]):
      chosen[i]=w;yield from back(k+1)
   yield from back(0)
if __name__ == '__main__':
    found = next(candidates(), None)
    print('compatible witness:', found)
    if found is not None:
        raise ValueError('two cross letters with the same doubled rows coexist')
