"""Build small integer-infeasibility trees for each forced face; replay all leaves without SciPy."""
from collections import Counter
import json
from math import ceil
from pathlib import Path
import sys
import time

from anchor_linear import cols, find_dual, model, verify_dual
from near_saturated_faces import RESULTS
from match import Target, check_injection
from q21_partition import compatible


def shift(data,lo,hi):
    variables,_,eq,tar,ineq,lim=data
    def corrected(matrix,values):
        return [v-sum(w*x for w,x in zip(row,lo) if x) for v,row in zip(values,matrix)]
    return (variables,[h-l for h,l in zip(hi,lo)],eq,corrected(eq,tar),ineq,corrected(ineq,lim))


def unit_failure(d):
    _,upper,E,s,A,b=d
    for i,limit in enumerate(b):
        if limit<0:return ("upper",i)
    for i,limit in enumerate(s):
        if limit<0 or sum(u*w for u,w in zip(upper,E[i]))<limit:return ("equality",i)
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
    if time.monotonic()>deadline or stats["nodes"]>=175:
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


def replay(tree,fixed,data,bans,lo,hi):
    if "open" in tree:return Counter(open=1)
    if "unit" in tree:
        assert tuple(tree["unit"])==unit_failure(shift(data,lo,hi))
        return Counter(unit=1)
    if "dual" in tree:
        r=tree["dual"];penalties=[0]*len(data[-1])
        for i,w in r["penalties"]:penalties[i]=w
        assert verify_dual(shift(data,lo,hi),r["alpha"],penalties)==r["margin"]>0
        return Counter(dual=1)
    children=[]
    if "split" in tree:
        i,k=tree["split"]
        assert 0<=i<len(hi) and lo[i]<=k<hi[i]
        first=hi.copy();first[i]=k
        second=lo.copy();second[i]=k+1
        children=[(lo,first),(second,hi)]
    else:
        counts=dict(tree["counts"])
        assert len(counts)==len(tree["counts"]) and all(0<=i<len(hi) and 0<h<=hi[i] for i,h in counts.items())
        tags=[-1]*len(fixed)+[i for i in range(len(hi)) for _ in range(counts.get(i,0))]
        tab=list(fixed)+[data[0][i] for i in tags[len(fixed):]]
        inst=tree["forbidden"]
        if "binary" in inst:
            labels=inst["binary"];a,b=labels
            assert 0<=a<b<len(tab) and not compatible(tab[a],tab[b])
        else:
            labels=inst["labels"]
            assert 0 <= inst["ban"] < len(bans)
            check_injection(bans[inst["ban"]],tab,inst["rows"],labels)
        need=Counter(tags[z] for z in labels if tags[z]>=0)
        prefix=lo.copy()
        for i,m in sorted(need.items()):
            if prefix[i]>=m:continue
            assert m<=hi[i]
            upper=hi.copy();upper[i]=m-1;children.append((prefix,upper))
            prefix=prefix.copy();prefix[i]=m
    assert len(children)==len(tree["children"])
    total=Counter(forbidden=1) if "forbidden" in tree else Counter(split=1)
    for node,(l,h) in zip(tree["children"],children):
        total.update(replay(node,fixed,data,bans,l,h))
    return total


def run(mode,q,index,parts,source):
    n={21:57,22:59,23:61}[q]
    # These stable orders are used by both the encoder and the exact checker.
    bans=tuple(cols(s) for s in (RESULTS/"issue16-four-remaining/extension-cores.txt").read_text().splitlines())
    anchors=(source/f"primary-{q}.txt").read_text().splitlines()
    expected={21:17,22:101,23:273}
    assert len(set(anchors))==len(anchors)==expected[q]
    chosen=range(index,len(anchors),parts)
    root=Path("evidence"); ledger=root/"trees.jsonl"
    if mode=="build":
        with ledger.open("w") as log:
            for i in chosen:
                p=anchors[i];fixed=cols(p);data=model(q,n,p,bans);bound=data[1];stats=Counter()
                tree=proof(fixed,data,bans,[0]*len(bound),bound,time.monotonic()+18,stats)
                print(json.dumps(dict(index=i,anchor=p,tree=tree)),file=log,flush=True)
    else:
        raw=[json.loads(s) for s in ledger.read_text().splitlines()]
        assert [r["index"] for r in raw]==list(chosen)
        rows=[]
        for r in raw:
            i=r["index"];p=anchors[i];assert r["anchor"]==p
            data=model(q,n,p,bans)
            stats=replay(r["tree"],cols(p),data,bans,[0]*len(data[1]),data[1])
            rows.append(dict(index=i,excluded=stats["open"]==0,leaves=stats))
        (root/"verified.json").write_text(json.dumps(dict(q=q,n=n,part=index,parts=parts,rows=rows))+"\n")
        print(json.dumps(dict(q=q,n=n,orbits=len(rows),excluded=sum(r["excluded"] for r in rows))))


if __name__=="__main__":
    run(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),Path(sys.argv[5]))
