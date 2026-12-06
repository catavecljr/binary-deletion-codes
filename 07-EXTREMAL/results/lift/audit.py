"""Independent ordered rank audit. No project modules or coordinate permutations."""
from itertools import product, combinations, combinations_with_replacement as multisets
from functools import cache
from collections import Counter
from math import comb
import json

@cache
def tables(a,b):
    return [rows for rows in product(list(multisets(range(3),b)),repeat=a)
            if all(all(x<=y for x,y in zip(u,v)) and
                   all(x<y for x,y in zip(u,v[1:])) for u,v in zip(rows,rows[1:]))]

def audit():
    tiles=set()
    minima={}
    for a,b,c in product(range(1,4),repeat=3):
        target=3*(a+b+c-6)
        if target<=0: continue
        best=28
        for X,Y,Z in product(tables(a,b),tables(a,c),tables(b,c)):
            cells={X[i][j]+3*Y[i][t]+9*Z[j][t] for i in range(a)
                   for j in range(b) for t in range(c)}
            best=min(best,len(cells))
            if len(cells)==target:
                tiles.add((sum(1<<v for v in cells),(a,b,c)))
        assert best>=target
        key=tuple(sorted((a,b,c)))
        assert minima.setdefault(key,best)==best
    # Work downwards from the highest unfilled bit. Keep all ordered lengths.
    buckets=[[] for _ in range(27)]
    for mask,v in tiles: buckets[mask.bit_length()-1].append((mask,v))
    @cache
    def cover(board):
        if not board:return {(0,0,0,0)}
        return {(e+1,x+a,y+b,z+c)
                for mask,(a,b,c) in buckets[board.bit_length()-1] if board&mask==mask
                for e,x,y,z in cover(board-mask)}
    V=cover(2**27-1)
    residues=sorted({(x%3,y%3,z%3) for _,x,y,z in V})
    same=sorted({(e,*sorted((x,y,z))) for e,x,y,z in V if x%3==y%3==z%3})
    assert (len(tiles),len(V),min(t[0] for t in V))==(864,114,5)
    assert (1,1,1) not in residues
    for q in range(3,56):
        n=2*q+3
        possible=any(e<=q and all((n-v)%3==0 and 0<=n-v<=3*(q-e) for v in (a,b,c))
                     for e,a,b,c in V)
        assert possible==(q>=9 and q%3!=2)
    margins={}
    for h in range(4,11):
        def margin(f):
            return sum(minima.get(t,t[1]) for t in combinations(f,3))-3*(sum(f)-6)
        margins[h]=min(map(margin,multisets([1,2,3],h)))
        assert 2*margins[h]>=comb(h,3)
    # Independent lower witnesses. Check subsequences directly.
    for row in [('0111222333','3332221110','2100032132'),
                ('11100022236444755533','76663337452722000111','55443602150777466'),
                ('BDDAABCC','ECCAAEDD','DBBADEE','CEEACBB'),
                ('IIBGDDAABCCHH','HHEFCCAAEDDII','DGGBBIADEEFF','CFFEEHACBBGG'),
                ('0'*18,'1'*18,'0'*9+'1'*9,'1'*9+'0'*9,'01'*9)]:
        r={3:4,4:3,5:11}[len(row)]
        if len(row)<5:assert all(max(Counter(w).values())<r for w in row)
        balls=[set(combinations(w,r)) for w in row]
        assert all(not a&b for a,b in combinations(balls,2))
    return dict(minima={''.join(map(str,t)):v for t,v in minima.items()},
                tiles=len(tiles),ordered_vectors=len(V),residues=residues,equal=same,
                high_support_margins=margins,positive_families_checked=5)

if __name__=='__main__':
    if not __debug__:raise SystemExit('enable assertions')
    print(json.dumps(audit(),indent=2))

