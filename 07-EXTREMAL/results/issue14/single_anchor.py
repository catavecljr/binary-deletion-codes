from pathlib import Path
import runpy
from itertools import product,combinations
from functools import cache
mod=runpy.run_path(str(Path(__file__).with_name('single_weak.py'))); M=mod['rank_matrices_cached']
@cache
def allowed(A,r):
    f,g=len(A),len(A[0]); out=[]
    for x in range(f+1):
        mask=0
        for y in range(g+1):
            if all(A[i][j]<r for i in range(x) for j in range(y)) and all(A[i][j]>r for i in range(x,f) for j in range(y,g)):
                mask|=1<<y
        out.append(mask)
    return out

def choices(m,n,r):return [(A,allowed(tuple(map(tuple,A)),r)) for A in M(m,n)]

def filters(f,g,h,marker):
    credit=3*(f+g+h-6); cap=credit+2;found=set();r,a,b=marker
    L=choices(f,g,r);Y=choices(f,h,a);Z=choices(g,h,b)
    t=0 if r==0 else f
    for B,bxz in Y:
        if not bxz[t]:continue
        for C,c in Z:
            mids=sum(1<<i for i,s in enumerate(c) if s & bxz[t]);
            if not mids:continue
            yz=[sum({1<<(3*B[i][k]+C[j][k]) for k in range(h)}) for i,j in product(range(f),range(g))]
            for A,axy in L:
                if not axy[t]&mids:continue
                mask=0
                for i,row in enumerate(A):
                    for j,x in enumerate(row):mask |= yz[g*i+j]<<(9*x)
                if mask.bit_count()<=cap:found.add(mask)
    return [(m,f,h,m.bit_count()-credit) for m in found]

def go(marker):
    cells=[[] for _ in range(27)];count=0
    for f,h in product((1,2,3),repeat=2):
        for t in filters(f,3,h,marker):cells[t[0].bit_length()-1].append(t);count+=1
    # Only a witness is needed when the relaxation remains feasible.
    @cache
    def visit(board,e,x,z,s):
        if min(s,x-e,z-e,3*e-x,3*e-z)<0:return False
        if not e:return (not x and not z and board.bit_count()==s)
        if not board:return False
        k=board.bit_length()-1
        if s and visit(board^(1<<k),e,x,z,s-1):return True
        return any(cost<=s and m&board==m and visit(board^m,e-1,x-a,z-b,s-cost) for m,a,b,cost in cells[k])
    r,a,b=marker;ok=visit((2**27-1)^(1<<(9*r+3*a+b)),5,13,10,2); print(marker,count,ok,visit.cache_info()); return ok
if __name__=='__main__':
    for m in ((0,0,2),(2,2,0)): assert not go(m)
