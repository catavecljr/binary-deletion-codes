"""Generate rank-mask input, or join the seven q=19 high-support layouts."""
import argparse
from functools import cache
from itertools import combinations, combinations_with_replacement, product, permutations
import json
from pathlib import Path


FACES=list(combinations(range(4),3))
BOARDS=[
    ((1,1,3,3),),
    ((1,2,3,3),),
    ((1,3,3,3),),
    ((1,1,2,3),(2,3,1,1)),
    ((1,1,3,3),(1,1,3,3)),
    ((1,1,3,3),(1,2,3,3)),
    ((1,1,3,3),(1,1,3,3),(1,1,3,3)),
]
P={(1,1,1):1,(1,1,2):1,(1,1,3):1,(1,2,2):2,(1,2,3):2,(1,3,3):3,
   (2,2,2):4,(2,2,3):4,(2,3,3):6,(3,3,3):9}


@cache
def matrices(f,g):
    out=[]
    def step(prefix):
        i,j=divmod(len(prefix),g)
        if i==f:
            out.append(prefix)
            return
        low=max(1,prefix[-1] if j else 1,prefix[-g] if i else 1,
                1+prefix[-g-1] if i and j else 1)
        for value in range(low,4-min(f-i-1,g-j-1)):
            step(prefix+(value,))
    step(())
    return out


def emit(path):
    with path.open('w',encoding='ascii') as out:
        for v in combinations_with_replacement(range(1,4),3):
            f,g,h=v
            masks=set()
            # Every board in the seven layouts has at most two discretionary cells.
            cap=P[v]+2
            for b,c in product(matrices(f,h),matrices(g,h)):
                pairs=[]
                for i,j in product(range(f),range(g)):
                    yz=0
                    for k in range(h):
                        yz |= 1 << (3*(b[i*h+k]-1)+c[j*h+k]-1)
                    pairs.append(yz)
                for a in matrices(f,g):
                    mask=0
                    for x,yz in zip(a,pairs):
                        mask |= yz << (9*(x-1))
                    if mask.bit_count()<=cap:
                        masks.add(mask)
            assert min(x.bit_count() for x in masks)==P[v]
            for w in sorted(set(permutations(v))):
                pi=next(p for p in permutations(range(3)) if tuple(v[i] for i in p)==w)
                pairs=((0,1),(0,2),(1,2))
                coords=[pairs.index(tuple(sorted((pi[i],pi[j])))) for i,j in pairs]
                translate=[1 << (9*t[coords[0]]+3*t[coords[1]]+t[coords[2]])
                           for t in product(range(3),repeat=3)]
                print(''.join(map(str,w)),P[v],len(masks),file=out)
                for mask in sorted(masks):
                    print(sum(bit for i,bit in enumerate(translate) if mask>>i&1),file=out)


def jobs():
    suites=[]
    for vs in BOARDS:
        rows=[]
        for t in FACES:
            high=[tuple(v[i] for i in t) for v in vs]
            cells=sum(P[tuple(sorted(v))] for v in high)
            slack=(27-cells)%3
            surplus=(27-cells-slack)//3
            min_e=(surplus+(1 if (3,3,3) in high else 0))//2
            rows.append((high,slack,surplus,min_e))
        assert sum(row[2] for row in rows)+sum(sum(v)-6 for v in vs)==34
        suites.append([(high,r,z,lo,19-len(vs)-sum(other[3] for other in rows)+lo)
                       for high,r,z,lo in rows])
    return suites


def key(high,slack,e):
    return '_'.join([''.join(map(str,v)) for v in sorted(high)]+[str(slack),str(e)])


def join(folder):
    result=[]
    for vs,rows in zip(BOARDS,jobs()):
        choices=[]
        for high,r,z,lo,hi in rows:
            options=[]
            for e in range(lo,hi+1):
                p=folder/(key(high,r,e)+'.json')
                row=json.loads(p.read_text(encoding='utf-8-sig'))
                assert row['slack']==r and row['e']==e and sorted(row['marked'])==sorted(''.join(map(str,v)) for v in high)
                for x,y in row['length_pairs']:
                    w=6*e+z-x-y
                    assert all(e<=u<=3*e for u in (x,y,w))
                    options.append((e,x,y,w))
            choices.append(options)
        # Record one consistent selection for each attainable sum. Permutations of
        # the four words have already been fixed by choosing the layout.
        initial=(len(vs),*(sum(v[i] for v in vs) for i in range(4)))
        states={initial:()}
        for t,opts in zip(FACES,choices):
            new={}
            for (count,*lengths),prefix in states.items():
                for opt in opts:
                    e,*v=opt
                    if count+e>19:
                        continue
                    total=lengths.copy()
                    for i,val in zip(t,v):
                        total[i]+=val
                    if max(total)<=37:
                        new.setdefault((count+e,*total),prefix+(opt,))
            states=new
        passed=[]
        for (e,*v),local in states.items():
            spare=19-e
            d=[(37-x)//3 for x in v]
            if all((37-x)%3==0 for x in v) and max(d)<=spare and sum(d)==2*spare:
                passed.append(dict(letters=e,lengths=v,edge_degrees=d,example_boards=local))
        result.append(dict(layout=vs,local_counts=list(map(len,choices)),total_states=len(states),passed=passed))
    print(json.dumps(result,separators=(',',':')))


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    sub=ap.add_subparsers(dest='mode',required=True)
    sub.add_parser('emit').add_argument('path',type=Path)
    sub.add_parser('jobs')
    sub.add_parser('join').add_argument('path',type=Path)
    a=ap.parse_args()
    if a.mode=='emit':
        emit(a.path)
    elif a.mode=='join':
        join(a.path)
    else:
        cases={key(high,r,e) for layout in jobs() for high,r,z,lo,hi in layout for e in range(lo,hi+1)}
        print(*sorted(cases),sep='\n')
