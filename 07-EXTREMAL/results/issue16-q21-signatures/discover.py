"""Search for proof trees. Only discovery imports SciPy; the checker imports none of it."""
from collections import Counter
from math import ceil, gcd
import time
from geometry import compatible, verify_dual
from injection import Target
from trees import shift, unit_failure


def find_dual(data):
    import numpy as np
    from scipy.optimize import linprog
    from scipy.sparse import csc_matrix, hstack, identity
    points,bounds,E,tar,A,b=data
    mat=hstack([csc_matrix(E).T,-csc_matrix(A).T,-identity(len(points))],format="csc")
    result=linprog([-x for x in tar]+b+bounds,A_ub=mat,b_ub=np.zeros(len(points)),
                   bounds=[(-1,1)]*len(E)+[(0,1)]*len(A)+[(0,None)]*len(points),method="highs")
    assert result.success
    if result.fun>=-1e-7:return None
    for scale in (1000,10**6,10**9):
        multipliers=[round(z*scale) for z in result.x[:len(E)+len(A)]]
        g=0
        for v in multipliers:g=gcd(g,v)
        if not g:continue
        alpha=[v//g for v in multipliers[:len(E)]]
        weights=[v//g for v in multipliers[len(E):]]
        gap=verify_dual(data,alpha,weights)
        if gap>0:
            return dict(alpha=alpha,penalties=[(i,w) for i,w in enumerate(weights) if w],margin=gap)
    return None


def assignment(d):
    from scipy.optimize import linprog
    variables,ub,E,s,A,b=d
    score=[((i*71)%103)/103 for i in range(len(variables))]
    return linprog(score,A_ub=A,b_ub=b,A_eq=E,b_eq=s,bounds=list(zip([0]*len(ub),ub)),method="highs")


def restriction(fixed,vars,candidates,bans):
    # The returned multiplicities always come from explicit distinct letters.
    tags=[-1]*len(fixed)+[i for i,x in enumerate(candidates) for _ in range(x)]
    tab=list(fixed)+[vars[i] for i in tags[len(fixed):]]
    for i,a in enumerate(tab):
        for j,b in enumerate(tab[:i]):
            if not compatible(a,b):
                return dict(binary=[j,i]),Counter(tags[z] for z in (j,i) if tags[z]>=0)
    target=Target(tuple(tab))
    for j,ban in enumerate(bans):
        hit=target.embedding(ban)
        if hit:
            rows,indices=hit
            return dict(ban=j,rows=rows,labels=indices),Counter(tags[z] for z in indices if tags[z]>=0)
    return None,None


def proof(fixed,data,bans,lo,hi,deadline,stats):
    part=shift(data,lo,hi)
    direct=unit_failure(part)
    if direct:return {"unit":direct}
    if time.monotonic()>deadline or stats["nodes"]>=20000:
        stats["open"]+=1
        return {"open":"budget"}
    stats["nodes"]+=1
    res=assignment(part)
    if not res.success:
        dual=find_dual(part)
        if dual:return {"dual":dual}
        stats["open"]+=1
        return {"open":"no integer dual"}
    x=[min(h,max(l,l+float(y))) for l,h,y in zip(lo,hi,res.x)]
    support=[ceil(y-1e-7) for y in x]
    witness,need=restriction(fixed,data[0],support,bans)
    if witness:
        active=[[i,m] for i,m in sorted(need.items()) if lo[i]<m]
        assert all(m<=hi[i] for i,m in active)
        children=[]
        previous=lo.copy()
        for i,m in active:
            upper=hi.copy();upper[i]=m-1
            children.append(proof(fixed,data,bans,previous,upper,deadline,stats))
            previous=previous.copy();previous[i]=m
        return dict(forbidden=witness,counts=[[i,h] for i,h in enumerate(support) if h],children=children)
    fractions=[(min(y-int(y),1-y+int(y)),i,int(y)) for i,y in enumerate(x) if lo[i]<hi[i] and y-int(y)>1e-6 and 1-y+int(y)>1e-6]
    if not fractions:
        stats["open"]+=1
        return dict(open="candidate counts",counts=[[i,n] for i,n in enumerate(support) if n])
    _,i,k=max(fractions)
    first=hi.copy();first[i]=k
    second=lo.copy();second[i]=k+1
    return dict(split=[i,k],children=[proof(fixed,data,bans,lo,first,deadline,stats),
                                      proof(fixed,data,bans,second,hi,deadline,stats)])
