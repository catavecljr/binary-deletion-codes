from pathlib import Path
from itertools import permutations,product
from functools import cache
from collections import Counter
import sys,runpy
D=Path(__file__).parent
sys.path.insert(0,str(D));from local_audit import tight_tiles,rank_matrices_cached
src=runpy.run_path(str(D/'double_decompositions.py')); cases=src['go']
bins=[[] for b in range(27)]; opts=[(m,tuple(a or 3 for a in v)) for m,v in tight_tiles()];
for i,(m,v) in enumerate(opts): bins[m.bit_length()-1].append((m,i))
@cache
def covers(board,e):
    if not board:return [()] if not e else []
    if not e or board.bit_count()<3*e:return []
    return [tuple(sorted((i,)+r)) for m,i in bins[board.bit_length()-1] if board&m==m for r in covers(board^m,e-1)]
@cache
def sig(shape,private):
    e,x,y,z=private; t=tuple(a+b+c for a,b,c in zip((x,y,z),*shape));out=set()
    for cover in covers(2**27-1,e+2):
        sel=[opts[i] for i in cover];V=list(zip(*[v for m,v in sel]))
        if tuple(map(sum,V))!=t:continue
        for A,B in permutations(sel,2):
            if (A[1],B[1])==shape:out.add((A[0],B[0]))
    return out
@cache
def mats(v):
    f,g,h=v; out={};foridx=list(product(range(f),range(g),range(h)))
    for ia,A in enumerate(rank_matrices_cached(f,g)):
        for ib,B in enumerate(rank_matrices_cached(f,h)):
            for ic,C in enumerate(rank_matrices_cached(g,h)):
                bit=0
                for i,j,k in foridx:bit|=1<<(9*A[i][j]+3*B[i][k]+C[j][k]);
                if bit.bit_count()<=3*(sum(v)-6):out.setdefault(bit,set()).add((ia,ib,ic))
    return out
for mixed in (False,True):
    c=cases(mixed);shapes=sorted({(a,b) for l,r,a,b in c});
    u=((1,3,3),(1,3,3));v=((1,3,3),(2,3,3) if mixed else (1,3,3))
    for p,q in shapes:
        print(mixed,p,q,len(sig(u,p)),len(sig(v,q)))
@cache
def weakoutputs(f,ma,mb):
    x,y,u,v=f
    # 023 and 123 share R23. Their first two matrix IDs are R02,R03 / R12,R13.
    def pairs(S,m):
        out={}
        for j,k,i in mats(S)[m]:out[j,k]=out.get((j,k),0)|(1<<i)
        return out
    left=pairs((x,u,v),ma); right=pairs((y,u,v),mb); result=set()
    for (a,b),ids in left.items():
        for (c,d),ids2 in right.items():
            if not ids&ids2:continue
            for t in range(len(rank_matrices_cached(x,y))):
                mu=from_mat((x,y,u),t,a,c);mv=from_mat((x,y,v),t,b,d);result.add((mu,mv))
    return result
@cache
def from_mat(s,a,b,c):
    x,y,z=s;A=rank_matrices_cached(x,y)[a];B=rank_matrices_cached(x,z)[b];C=rank_matrices_cached(y,z)[c]
    return sum({1<<(9*A[i][j]+3*B[i][k]+C[j][k]) for i,j,k in product(range(x),range(y),range(z))})

def requests(mixed):
    ds=cases(mixed)
    shape=((1,1,3,3),(1,2 if mixed else 1,3,3));u=((1,3,3),(1,3,3));v=((1,3,3),(2,3,3) if mixed else (1,3,3)); seen={};
    for w0,w1,p,q in ds:
        for aa,bb in product(sig(u,p),sig(v,q)):
            for (m,n),(o,t) in product(weakoutputs(shape[0],aa[0],bb[0]),weakoutputs(shape[1],aa[1],bb[1])):
                if m&o or n&t:continue
                cap=3 if not mixed else 3
                if (m|o).bit_count()>cap or (n|t).bit_count()>cap:continue
                z=(w0,w1,m,o,n,t);seen.setdefault(z,(p,q,aa,bb))
    return seen
for mixed in (False,True):
    data=requests(mixed);print('requests',mixed,len(data),'one-board unique',len({(p,e,f) for x,y,m,o,n,t in data for p,e,f in [(x,m,o),(y,n,t)]}));
    import json
    (Path(sys.argv[2])/('double_mixed_'+str(int(mixed))+'.json')).write_text(json.dumps([list(key) for key in sorted(data)]))
