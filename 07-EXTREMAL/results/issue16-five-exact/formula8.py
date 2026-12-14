"""Generate the eight-letter formula from the stated order and chain conditions."""
from itertools import combinations, product
from functools import cache

pattern="0444 1231 4044 3133 2212 4314 4324 4404"
columns=[tuple(map(int,c)) for c in pattern.split()]
def generate():
    rows=[[a for a,c in enumerate(columns) for _ in range(c[i])] for i in range(4)]
    assert list(map(len,rows))==[22,19,18,26]
    clauses=[]
    def emit(*lits):
        clauses.append(" ".join(map(str,lits))+" 0\n")
    @cache
    def var(*_):
        return var.cache_info().misses
    def lt(r,i,j):
        assert i!=j
        return var(r,i,j) if i<j else -var(r,j,i)
    for r,row in enumerate(rows):
        for i,j in combinations(range(len(row)),2):
            if row[i]==row[j]:emit(lt(r,i,j))
        for i,j,k in combinations(range(len(row)),3):
            a,b,c=lt(r,i,j),lt(r,j,k),lt(r,i,k)
            emit(a,b,-c)
            emit(-a,-b,c)
    assert var.cache_info().misses==880
    for r,s in combinations(range(4),2):
        matches=[(i,j) for i,x in enumerate(rows[r]) for j,y in enumerate(rows[s]) if x==y]
        for i,j in matches:
            def level(t):return var(r,s,i,j,t)
            emit(-level(4),level(3))
            emit(-level(3),level(2))
            for k,l in matches:
                if i==k or j==l:continue
                a,b=-lt(r,i,k),-lt(s,j,l)
                emit(a,b,var(r,s,k,l,2))
                emit(a,b,-level(2),var(r,s,k,l,3))
                emit(a,b,-level(3),var(r,s,k,l,4))
                emit(a,b,-level(4))
    n=var.cache_info().misses
    return (f"p cnf {n} {len(clauses)}\n"+"".join(clauses)).encode()
