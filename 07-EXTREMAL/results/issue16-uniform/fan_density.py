"""Check two rich vertical-fiber groups together with every repeated-fiber face."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
from math import comb, prod
from pathlib import Path
import json
from earlier import lcs, square
from finite_field import lcs_lis, lcs_dp


def density_constant():
    corners=[(Fraction(1,10),0),(Fraction(1,15),Fraction(1,15)),
             (Fraction(1,21),Fraction(2,21)),(Fraction(1,28),Fraction(3,28)),
             (Fraction(1,36),Fraction(1,9)),(0,Fraction(1,9))]
    area=2*sum(x*v-y*u for (x,y),(u,v) in zip(corners,corners[1:]))
    assert area==Fraction(24799,793800) and 44*area<Fraction(100,12)
    def amplitude(a,b):
        vals=[a*(j-4)*(j-5)//2+b*(j-4) for j in range(10)]
        return max(vals)-min(vals)
    samples=0
    for a in range(-32,33):
        for b in range(-32,33):
            aa,bb=abs(a),abs(b)
            assert amplitude(a,b)==max(10*aa+5*bb,9*aa+6*bb,7*aa+7*bb,4*aa+8*bb,9*bb)
            samples+=1
    beta=area*Fraction(6,125)
    assert beta==Fraction(24799,16537500)
    return dict(unit_area=str(area),density_width=str(beta),signed_coefficient_checks=samples)


def interpolate(points):
    coeff=[Fraction(0),Fraction(0),Fraction(0)]
    for i,(x,y) in enumerate(points):
        (p,_),(q,_)=[t for j,t in enumerate(points) if j!=i]
        lead=Fraction(y,(x-p)*(x-q))
        for j,d in enumerate((1,-p-q,p*q)):coeff[j]+=lead*d
    return tuple(coeff)


def reconstruct():
    points=[(x,y) for x in range(-4,6) for y in (1,2)]
    k=len(points);eps=Fraction(1,10000)
    perturbed=[(x+eps*y,y) for x,y in points]
    grouping=defaultdict(list)
    for face in combinations(range(k),3):
        repeated=len({points[v][0] for v in face})<3
        nodes=perturbed if repeated else points
        poly=interpolate([nodes[v] for v in face])
        grouping[repeated,poly].append(face)
    # Every shared pair sees its common groups in reverse order.
    memberships=[{} for _ in points]
    for group,faces in grouping.items():
        repeated,(a,b,_)=group
        nodes=perturbed if repeated else points
        for v in {i for f in faces for i in f}:
            memberships[v][group]=2*a*nodes[v][0]+b
    group_pairs=0
    for x,y in combinations(range(k),2):
        shared=memberships[x].keys()&memberships[y].keys()
        key_a=lambda g:memberships[x][g]
        key_b=lambda g:memberships[y][g]
        assert len({key_a(g) for g in shared})==len(shared)
        assert sorted(shared,key=key_a)==sorted(shared,key=key_b,reverse=True)
        group_pairs+=comb(len(shared),2)

    template=json.loads(Path(__file__).with_name('fan-words.json').read_bytes())
    blocks=[{} for _ in points];count=0;fans=0
    for group,faces in grouping.items():
        repeated,(a,b,c)=group
        if not repeated and not a and not b and c in (1,2):
            vertices=sorted({v for face in faces for v in face})
            assert len(vertices)==10 and len(faces)==120
            for v,local in zip(vertices,template['rows']):blocks[v][group]=[count+t for t in local]
            count+=816;fans+=1
        else:
            chunks=defaultdict(list)
            for face in faces:
                for v,word in zip(face,square(0)):
                    key=prod(v-z for z in face if z!=v)
                    chunks[v].append((key,face,[count+t for t in word]))
                count+=7
            for v,chunk in chunks.items():
                blocks[v][group]=[x for _,_,word in sorted(chunk) for x in word]
    rows=[[x for group in sorted(parts,key=lambda g:(memberships[v][g],g))
           for x in parts[group]] for v,parts in enumerate(blocks)]
    assert all(max(Counter(w).values())<=4 for w in rows)
    C=comb(k,3);total=sum(map(len,rows));needed={t for x in rows for t in x}
    assert len(needed)==count==7*C-24*fans and 8*count+16*C-total==8*fans
    histogram=Counter()
    for i,j in combinations(range(k),2):
        v=lcs_lis(rows[i],rows[j]);assert v==lcs(rows[i],rows[j])==4
        # Separate prefix DP on one pair of each of the two geometric kinds.
        if (i,j) in ((0,1),(0,2)):assert v==lcs_dp(rows[i],rows[j])
        histogram[v]+=1
    return dict(k=k,groups=len(grouping),rich_groups=fans,repeated_fiber_groups=sum(g[0] for g in grouping),
                group_order_comparisons=group_pairs,q=count,total=total,L=8*count+16*C-total,
                pairs=histogram,max_word_length=max(map(len,rows)))


if __name__=='__main__':print(json.dumps(dict(polynomial_box=density_constant(),words=reconstruct())))
