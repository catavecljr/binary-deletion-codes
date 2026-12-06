"""q=19: the single 1133 letter, testing its exactly forced weak-face rank points."""
from collections import defaultdict
from functools import cache
from itertools import combinations, product
from pathlib import Path
import json,sys
from local_audit import rank_matrices_cached

@cache
def tiles(f,g,h):
    # Return private masks up to the total two-cell slack, grouped by bit index below.
    credit=3*(f+g+h-6); ms=set(); cap=credit+2
    if cap<1:return []
    for B,C in product(rank_matrices_cached(f,h),rank_matrices_cached(g,h)):
        yz=[sum({1<<(3*B[i][k]+C[j][k]) for k in range(h)}) for i,j in product(range(f),range(g))]
        for A in rank_matrices_cached(f,g):
            mask=0
            for a,v in zip((a for row in A for a in row),yz):mask|=v<<(9*a)
            if mask.bit_count()<=cap:ms.add(mask)
    # Any private tile may be replaced by a feasible strict subset. Freed cells are holes.
    out=[]
    for m in ms:
        bits=[1<<i for i in range(27) if m>>i&1]
        if any(m^b in ms for b in bits) or any(m^p^q in ms for p,q in combinations(bits,2)):continue
        out.append((m,f,h,m.bit_count()-credit))
    return out


def weak():
    # All five private letters have middle row multiplicity 3 as its length is 15.
    cells=[[] for _ in range(27)]
    for f,h in product((1,2,3),repeat=2):
        for t in tiles(f,3,h):cells[t[0].bit_length()-1].append(t)
    @cache
    def visit(board,e,x,z,s):
        if min(s,x-e,z-e,3*e-x,3*e-z)<0:return False
        if not e:return (not x and not z and board.bit_count()==s)
        if not board:return False
        top=board.bit_length()-1
        if s and visit(board^(1<<top),e,x,z,s-1):return True
        return any(cost<=s and m&board==m and visit(board^m,e-1,x-a,z-b,s-cost) for m,a,b,cost in cells[top])
    good={(r,a,b) for r,a,b in product(range(3),(0,2),(0,2)) if visit(((1<<27)-1)^(1<<(9*r+3*a+b)),5,13,10,2)}
    joint={p for p in good if (p[0],2-p[2],2-p[1]) in good}
    print('admissible singletons for (13,15,10)',sorted(good),'cross-compatible',sorted(joint),'states',visit.cache_info().currsize)
    return joint

if __name__=='__main__': assert weak()=={(0,0,2),(2,2,0)}
