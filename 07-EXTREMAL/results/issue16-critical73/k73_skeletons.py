"""Enumerate all oriented four- and five-point high-column cores at k=73."""
from collections import Counter
from itertools import combinations,combinations_with_replacement,permutations,product
import json

from odd_unit_geometry import embeds
from odd_unit_three import FACES,TYPES,options,partitions_with_shapes
from projected_price import rank


INFO={s:options(s) for s in TYPES}


def metadata(cols):
    k=len(cols[0]);faces=list(combinations(range(k),3))
    affected={t:dict(P=[],U=[],w=0) for t in faces}
    spare=4;R=12;fees=[0]*k
    for col in cols:
        nonzero=sorted((x,i) for i,x in enumerate(col) if x)
        f=''.join(str(x) for x,i in nonzero)
        idx=[i for x,i in nonzero]
        D,delta,weights,selected=INFO[f]
        R-=D
        spare-=delta
        for i,v in enumerate(idx):
            fees[v]+=((sum(i in s for s in selected)-1)*col[v])%4
        for ft,w in zip(FACES,weights):
            face=tuple(sorted(idx[i] for i in ft))
            entry=affected[face]
            proj=''.join(str(col[v]) for v in face)
            entry['P' if ft in selected else 'U'].append(proj)
            entry['w']+=w
    spare-=2*R
    if spare not in (0,4) or not 0<=R<=2:
        return None
    for d in affected.values():
        d['ell']=(d['w']+3)//4
        d['gap']=4*d['ell']-d['w']
    if sum(d['gap'] for d in affected.values())!=R:
        return None
    for subset in range(1,1<<k):
        used=sum(f for i,f in enumerate(fees) if subset>>i&1)
        used+=sum(d['ell'] for face,d in affected.items() if all(subset>>v&1 for v in face))
        if used>3*subset.bit_count()+spare:
            return None
    return dict(k=k,columns=cols,rank_gap=R,spare=spare//4,fees=fees,
                faces=[dict(vertices=t,**d) for t,d in affected.items()])


def generate():
    out=[]
    for n in range(1,7):
        for kinds in combinations_with_replacement(TYPES,n):
            R=12-sum(INFO[s][0] for s in kinds)
            spare=4-2*R-sum(INFO[s][1] for s in kinds)
            if R<0 or spare not in (0,4):
                continue
            shapes=partitions_with_shapes([INFO[s][2] for s in kinds],R)
            feasible=[shape for shape in shapes if embeds(kinds,shape,R,spare//4,INFO) is not None]
            if not feasible:
                continue
            full=any(sum(bool(x) for x in INFO[s][2])==4 for s in kinds)
            assert feasible==([(1,1,1,1)] if full else [(1,1,1)])
            for k in ((4,) if full else (4,5)):
                seen=set()
                counts=Counter(kinds)
                rows=[]
                for s,count in counts.items():
                    if k==4:
                        domain=sorted(set(permutations(map(int,s))))
                    else:
                        assert s in ('1144','1244')
                        domain=[]
                        for a,b in combinations(range(2,5),2):
                            for w in set(permutations(map(int,s[:2]))):
                                domain.append(tuple(w)+tuple(4 if v in (a,b) else 0 for v in range(2,5)))
                        domain.sort()
                    rows.append(combinations_with_replacement(domain,count))
                for picked in product(*rows):
                    cols=tuple(sorted(x for group in picked for x in group))
                    if cols in seen:
                        continue
                    permutations_here=permutations(range(4)) if k==4 else (w+t for w in permutations(range(2)) for t in permutations(range(2,5)))
                    orbit={tuple(sorted(tuple(c[v] for v in p) for c in cols)) for p in permutations_here}
                    seen.update(orbit)
                    cols=min(orbit)
                    case=metadata(cols)
                    if case is not None and (k==4 or all(any(c[v] for c in cols) for v in range(k))):
                        out.append(case)
    return out


if __name__=='__main__':
    print(json.dumps(generate()))
