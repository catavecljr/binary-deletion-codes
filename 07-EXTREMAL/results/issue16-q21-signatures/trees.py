"""Check bounded integer linear contradictions and explicit subprofile injections."""
from collections import Counter
from geometry import compatible, verify_dual
from injection import check_injection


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
