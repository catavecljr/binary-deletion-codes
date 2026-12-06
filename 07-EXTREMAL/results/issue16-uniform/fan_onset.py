"""Build the short quotas, split faces and padding edges for the fan-onset construction."""
from collections import Counter
from functools import lru_cache
from itertools import combinations
from math import comb
import argparse,json


@lru_cache(maxsize=None)
def regular_lengths(d):
    v=2+2*d
    L=[16*d*d+48*d]*2+[56*d-16+15]*(2*d)
    for f in combinations(range(v),3):
        w=sum(i<2 for i in f)
        if w==2 or (w==1 and (f[1]<2+d)!=(f[2]<2+d)):
            continue
        for i,x in zip(f,(28,28,16)):L[i]+=x
    return tuple(L)


def arrange(k,s,output=None):
    loss=8*s-5*k
    odd=loss%2
    bulk=loss-odd
    assert 8*s//k==5 and bulk>=8
    f,r=divmod(bulk,8)
    sizes=[8]*(f-1)+[8+r]
    delta=[0]*k
    special=[frozenset() for _ in range(k)]
    position=0
    for size in sizes:
        d=size//2
        local=regular_lengths(d)
        group=frozenset(range(position,position+len(local)))
        for i,n in enumerate(local):
            # Every face of this block chooses the largest index in the virtual reference.
            delta[position+i]=n-28*comb(len(local)-1,2)+12*comb(i,2)
            special[position+i]=group
        position+=len(local)
    if odd:
        group=frozenset(range(position,position+3))
        for i,x in zip(sorted(group),(-1,-3,3)):
            delta[i]=x;special[i]=group
        position+=3
    assert position<=k
    c=[(d-1)%4 for d in delta]
    assert Counter(c)==Counter({3:k-loss-2*odd,2:loss+odd,0:odd})
    normal=[i for i,x in enumerate(c) if x==3]
    medium=[i for i,x in enumerate(c) if x==2]
    assert len(normal)%4==len(medium)%2==0
    transfers=[]
    def block(group,edges):
        for i,j,x in edges:
            transfers.append((group[i],group[j],x,frozenset(group)))
    for i in range(0,len(normal),4):
        edges=[(0,j,3) for j in (1,2,3)] if k%3==0 else [(0,1,1),(1,2,2),(2,3,3)]
        block(normal[i:i+4],edges)
    for i in range(0,len(medium),2):block(medium[i:i+2],[(0,1,2)])
    E=len(transfers); doub=s+3*bulk-E
    assert doub==27*s-17*k-2*odd and doub>=0
    degree=Counter(i for a,b,x,_ in transfers for i in (a,b))
    D=comb(k-1,2)
    z=[(d-x-5)//4 for d,x in zip(delta,c)]
    assert all(4*y==d-x-5 for y,d,x in zip(z,delta,c))
    p=[(-D-y-degree[i])%3 for i,y in enumerate(z)]
    total=E+2*doub
    remainder=total-sum(p)
    assert remainder>=0 and remainder%3==0 and remainder//3<=k
    for i in range(remainder//3):p[i]+=3
    quota=[(D+y+degree[i]+p[i])//3 for i,y in enumerate(z)]
    assert all(3*h==D+y+degree[i]+p[i] for i,(h,y) in enumerate(zip(quota,z)))
    assert sum(quota)==comb(k,3)
    # Choose all full-edge endpoints before assigning the remaining short endpoints.
    left=p.copy()
    if 0<doub<5:
        ep=[i for i,q in enumerate(left) if q][:2*doub]
    else:
        ep=[i for i,q in enumerate(left) for _ in range(q)][:2*doub]
    assert len(ep)==2*doub
    for i in ep:left[i]-=1
    assert all(i<j for i,j in zip(ep[:doub],ep[doub:]))
    slots=[i for i,q in enumerate(left) for _ in range(q)]
    exempt=[]
    for a,b,x,grp in transfers:
        restricted=special[a] if a in special[b] else frozenset()
        exempt.append(grp|restricted)
    fixed=0
    for i in range(E):
        if slots[i] in exempt[i]:
            j=next(j for j in range(E) if slots[j] not in exempt[i] and slots[i] not in exempt[j])
            slots[i],slots[j]=slots[j],slots[i];fixed+=1
    fs=set()
    adds=delta.copy()
    for (a,b,x,_),i,ban in zip(transfers,slots,exempt):
        assert i not in ban
        f=frozenset((a,b,i));assert f not in fs;fs.add(f)
        adds[i]+=4;adds[a]+=x;adds[b]+=4-x
    for i in ep:adds[i]+=4
    assert all(28*D-12*h+x==24*D+5 for h,x in zip(quota,adds))
    if output is not None:
        result = {"quotas":quota, "fan_sizes":sizes, "weak":odd,
                  "splits":[[a,b,i,x] for (a,b,x,_),i in zip(transfers,slots)],
                  "edges":[[i,j] for i,j in zip(ep[:doub],ep[doub:])]}
        output.write_text(json.dumps(result)+"\n",encoding="ascii")
    return dict(k=k,s=s,L=loss,regular_strong_sizes=sizes,weak_squares=odd,splits=E,
                full_edges=doub,swap_count=fixed,min_quota=min(quota),max_quota=max(quota))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--case',nargs=2,type=int)
    args=parser.parse_args()
    if args.case:print(json.dumps(arrange(*args.case)))
    else:
        holes=[]
        for k in range(1,55):
            s=(17*k+26)//27
            if 27*s-17*k<2*(k%2):holes.append(k%54)
        assert holes==[19,27]
        samples=[(k,s) for start in (216,1000) for k in range(start,start+54)
                 for s in range((17*k+26)//27+(k%54 in holes),(19*k+29)//30)]
        plans=[arrange(k,s) for k,s in samples]
        extrema=[]
        for d in range(4,8):
            lengths=regular_lengths(d)
            deltas=[n-28*comb(1+2*d,2)+12*comb(i,2) for i,n in enumerate(lengths)]
            extrema.append((min(deltas),max(deltas)))
        assert extrema==[(-224,79),(-340,103),(-480,127),(-644,151)]
        print(json.dumps(dict(holes=holes,delta_extrema=extrema,plans=len(plans),
                              examples=[plans[0],plans[1],plans[-1]])))
