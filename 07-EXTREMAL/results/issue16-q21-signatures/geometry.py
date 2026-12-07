"""Necessary integer restrictions on the multiplicity table for four words of length 57."""
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, permutations, product
from math import ceil

FACES = tuple(combinations(range(4), 3))
CAP = (6, 10, 16, *((64, 16, 9, 4, 1, 3) * 4))


def rank(col):
    a, b, c = sorted(col)
    if a == 0:
        return 0
    return a*b if a+b+c>8 else max(b+2*a-2, ceil(a*b*c/4))


@lru_cache(None)
def binary_domains(a,b):
    n=a+b
    all_masks=set()
    for ones in combinations(range(n),b):
        seq=['0']*n
        for i in ones:
            seq[i]='1'
        mask=0
        for five in combinations(range(n),5):
            v=0
            for i in five:
                v=2*v+int(seq[i])
            mask |= 1<<v
        all_masks.add(mask)
    minimal=[]
    for mask in sorted(all_masks,key=int.bit_count):
        if not any(other&mask==other for other in minimal):
            minimal.append(mask)
    return tuple(minimal)


@lru_cache(None)
def binary_ok(pairs):
    domains=sorted((binary_domains(*p) for p in pairs),key=len)
    def pick(i, occupied):
        if i==4:
            return True
        return any(not m&occupied and pick(i+1,occupied|m) for m in domains[i])
    return pick(0,0)


@lru_cache(None)
def cost(c):
    faces = [tuple(c[i] for i in t) for t in FACES]
    z = list(map(rank, faces))
    h = [[max(0, sum(t)-8-j) for t in faces] for j in range(4)]
    local = tuple(v for i in range(4) for v in (z[i], *(h[j][i] for j in range(4)), int(sum(faces[i]) >= 11)))
    slack = (70+sum(z)+2*sum(h[1])+2*sum(h[2])-8*sum(c),
             50+sum(z)+2*sum(h[1])-6*sum(c), 32+sum(z)-4*sum(c))
    assert min(slack) >= 0
    return slack+local


def compatible(a, b):
    return binary_ok(tuple(sorted(zip(a, b))))


def anchors():
    groups = []
    checked = 0
    for two, three, four in product(combinations_with_replacement(range(5), 2),
                                    combinations_with_replacement(range(5), 2), range(5)):
        fixed = tuple((s, 4, 4, v) for s, vals in ((2, two), (3, three), (4, (four,))) for v in vals)
        checked += 1
        room = tuple(u-sum(v) for u, v in zip(CAP, zip(*map(cost, fixed))))
        if min(room) >= 0 and all(compatible(a, b) for a, b in combinations(fixed, 2)):
            groups.append((fixed, room))
    assert (checked, len(groups)) == (1125, 17)
    return groups


def canonical(p):
    return min(tuple(sorted(tuple(c[i] for i in rows) for c in p)) for rows in permutations(range(3)))


def faces(delta):
    patterns=tuple(sorted({tuple(sorted(c)) for c in product(range(5),repeat=3) if sum(c)>=10}))
    assert patterns==((2,4,4),(3,3,4),(3,4,4),(4,4,4))
    seeds=set()
    for a,b,c,d in product(range(9),range(9),range(4),range(2)):
        sizes=(a,b,c,d)
        if d+c>3 or sum(sizes)>8:continue
        hs=tuple(sum(max(0,sum(t)-8-j)*n for t,n in zip(patterns,sizes)) for j in range(4))
        if any(h>(4-j)**2 for j,h in enumerate(hs)) or sum(n*rank(t) for t,n in zip(patterns,sizes))>64:continue
        if 13-hs[1]-hs[2]>delta:continue
        oriented=[list(combinations_with_replacement(sorted(set(permutations(t))),n)) for t,n in zip(patterns,sizes)]
        for groups in product(*oriented):
            seeds.add(canonical(sum(groups,())))
    return seeds


def cols(p):
    return tuple(tuple(map(int,s)) for s in p.split())


def sub(a,b):
    return all(x<=y for x,y in zip(a,b))


@lru_cache(maxsize=2048)
def orientations(ban):
    return tuple(sorted({tuple(sorted(tuple(c[i] for i in p) for c in ban)) for p in permutations(range(3))}))


@lru_cache(maxsize=4096)
def face_rules(fixed,bans):
    rules={}
    for ban in bans:
        for small in orientations(ban):
            attainable={0}
            for a in fixed:
                edges=sum(1<<i for i,c in enumerate(small) if sub(c,a))
                if edges:
                    more=set()
                    for m in attainable:
                        options=edges&~m
                        while options:
                            bit=options&-options;options-=bit
                            more.add(m|bit)
                    attainable.update(more)
            best=max(map(int.bit_count,attainable))
            for mask in attainable:
                if mask.bit_count()!=best:continue
                rest=[p for i,p in enumerate(small) if not (mask>>i)&1]
                if not rest:
                    raise ValueError("A forbidden triple already embeds in the fixed face")
                t=tuple(map(max,zip(*rest)))
                limit=len(rest)-1
                if t not in rules or limit<rules[t]:
                    rules[t]=limit
    return tuple(sorted(rules.items()))


def model(q,n,anchor,bans):
    fixed=cols(anchor)
    remaining=q-len(fixed)
    rows=[n-sum(c[i] for c in fixed) for i in range(4)]
    caps=(70*q+360-32*n,50*q+328-24*n,32*q+256-16*n,*((64,16,9,4,1,3)*4))
    room=tuple(x-sum(y) for x,y in zip(caps,zip(*map(cost,fixed))))
    rules=[]
    for face in combinations(range(4),3):
        f=tuple(sorted(tuple(c[i] for i in face) for c in fixed))
        for p,limit in face_rules(f,bans):
            threshold=[0]*4
            for i,v in zip(face,p):threshold[i]=v
            rules.append((tuple(threshold),limit))
    bounds={}
    for c in product(range(5),repeat=4):
        if sum(c[:3])>=10:continue
        cap=min([remaining]+[u//v for u,v in zip(room,cost(c)) if v]+[u//v for u,v in zip(rows,c) if v])
        if not cap or any(not compatible(c,a) for a in fixed):continue
        cap=min([cap]+[b for t,b in rules if sub(t,c)])
        if cap:bounds[c]=cap
    patterns=list(bounds)
    inequalities=[[cost(c)[i] for c in patterns] for i in range(len(room))]
    limits=list(room)
    for t,b in rules:
        w=[int(sub(t,c)) for c in patterns]
        if sum(wi*u for wi,u in zip(w,bounds.values()))>b:
            inequalities.append(w);limits.append(b)
    # If two copies of incompatible columns both occur, their binary restrictions
    # would be a forbidden four-word pair of letters. The valid convex hull bound
    # for x/u + y/v <= 1 uses the two integer caps u,v.
    for i,c in enumerate(patterns):
        for j,d in enumerate(patterns[:i]):
            if compatible(c,d):continue
            u,v=bounds[c],bounds[d]
            w=[0]*len(patterns);w[i]=v;w[j]=u
            inequalities.append(w);limits.append(u*v)
    eq=[[1]*len(patterns)]+[[c[i] for c in patterns] for i in range(4)]
    return patterns,list(bounds.values()),eq,[remaining]+rows,inequalities,limits


def verify_dual(model,alpha,weights):
    keys,bound,eq,targets,ineq,limits=model
    assert len(alpha)==len(eq)==len(targets) and len(weights)==len(ineq)==len(limits)
    assert all(type(v) is int for v in alpha+weights) and min(weights,default=0)>=0
    lhs=sum(x*y for x,y in zip(alpha,targets))-sum(x*y for x,y in zip(weights,limits))
    rhs=sum(u*max(0,sum(a*eq[j][i] for j,a in enumerate(alpha))-sum(b*ineq[j][i] for j,b in enumerate(weights) if b))
            for i,u in enumerate(bound))
    return lhs-rhs
