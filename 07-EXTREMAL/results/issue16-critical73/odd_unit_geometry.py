"""Embed every weight-bearing face of the loss-three, unit-slack profiles."""
from itertools import combinations,combinations_with_replacement,permutations
from functools import lru_cache
import json

from odd_unit_three import FACES,TYPES,options,partitions_with_shapes


def geometries(b,anchor):
    if not anchor:
        assert b==3
        yield ((0,1,2),(0,1,3),(0,2,3))
        yield ((0,1,2),(0,1,3),(0,1,4))
        return
    assert b in (4,5,6)
    if b==4:
        yield FACES
        return
    for shared in range(3):
        first=tuple(range(shared))+tuple(range(4,7-shared))
        current=FACES+(first,)
        if b==5:
            yield current
            continue
        old=max(first)+1
        for t in combinations(range(old+3),3):
            if t in current:
                continue
            new=tuple(v for v in t if v>=old)
            if new!=tuple(range(old,old+len(new))):
                continue
            yield current+(t,)


def choices(s,faces,info,size):
    loads,chosen=info[2:]
    f=tuple(map(int,s))
    active=[j for j,w in enumerate(loads) if w]
    correction=tuple(((sum(i in t for t in chosen)-1)*x)%4 for i,x in enumerate(f))
    result=set()
    if len(active)==2:
        assert loads[active[0]]==loads[active[1]] and not any(correction)
        for j,k in combinations(range(len(faces)),2):
            if len(set(faces[j])&set(faces[k]))==2:
                weights=tuple(loads[active[0]] if a in (j,k) else 0 for a in range(len(faces)))
                result.add((weights,(0,)*size))
    else:
        assert len(active)==4 and faces[:4]==FACES
        for p in permutations(range(4)):
            weights=[0]*len(faces)
            for j,face in enumerate(FACES):
                image=tuple(sorted(p[v] for v in face))
                weights[faces.index(image)]=loads[j]
            fees=[0]*size
            for v in range(4):
                fees[p[v]]=correction[v]
            result.add((tuple(weights),tuple(fees)))
    return sorted(result)


def carry_ok(faces,losses,fees,spare):
    for subset in range(1,1<<len(fees)):
        total=sum(a for i,a in enumerate(fees) if subset>>i&1)
        total+=sum(a for t,a in zip(faces,losses) if all(subset>>i&1 for i in t))
        if total>3*subset.bit_count()+4*spare:
            return False
    return True


def embeds(cols,shape,residue,spare,info):
    anchor=any(sum(bool(a) for a in info[s][2])==4 for s in cols)
    # Every 4-face column is on the unique anchor tetrahedron when b<=6.
    # Two 1134s would alone cost 14, plus >=4 on that tetrahedron.
    if cols.count('1134')>=2:
        assert 14+4>12+4*spare
        return None
    for faces in geometries(len(shape),anchor):
        size=1+max(max(t) for t in faces)
        placements=[choices(s,faces,info[s],size) for s in cols]
        for losses in set(permutations(shape)):
            capacity=tuple(4*a for a in losses)
            @lru_cache(maxsize=None)
            def visit(i,spare_grid,fees):
                if any(f>3+4*spare for f in fees):
                    return None
                if i==len(cols):
                    if sum(spare_grid)!=residue or not carry_ok(faces,losses,fees,spare):
                        return None
                    return ()
                for w,d in placements[i]:
                    if any(x>y for x,y in zip(w,spare_grid)):
                        continue
                    tail=visit(i+1,tuple(y-x for x,y in zip(w,spare_grid)),tuple(a+b for a,b in zip(fees,d)))
                    if tail is not None:
                        return ((w,d),)+tail
                return None
            path=visit(0,capacity,(0,)*size)
            if path is not None:
                return dict(faces=faces,losses=losses,placements=path)
    return None


def main():
    info={s:options(s) for s in TYPES}
    rows=[]
    for n in range(1,7):
        for cols in combinations_with_replacement(TYPES,n):
            R=12-sum(info[s][0] for s in cols)
            spare=4-2*R-sum(info[s][1] for s in cols)
            if R<0 or spare not in (0,4):
                continue
            shapes=partitions_with_shapes([info[s][2] for s in cols],R)
            witness=None
            for shape in shapes:
                witness=embeds(cols,shape,R,spare//4,info)
                if witness is not None:
                    break
            rows.append(dict(columns=cols,rank_slack=R,price_units=spare//4,shape_count=len(shapes),witness=witness))
    print(json.dumps(dict(arithmetic=len(rows),feasible=sum(x['witness'] is not None for x in rows),cases=rows)))


if __name__=='__main__':
    main()
