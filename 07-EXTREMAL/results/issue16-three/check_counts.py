"""Count rank-admissible complete multiplicity matrices directly by Burnside."""
import itertools
import json
from expand_witness import attach_edges, lcs


def fixed(q, n, perm):
    kinds={}
    for c in itertools.product(range(5),repeat=3):
        e=sum(c)-8
        x,y,_=sorted(c)
        k=0 if x==0 else x*y if e>0 else y+2*x-2
        if k-4*e<=4:
            kinds[c]=k-4*e
    rem=set(kinds)
    cap=4*q-n
    states={(0,0,0,0,0):1}
    while rem:
        v=min(rem)
        orbit=[]
        while v in rem:
            rem.remove(v)
            orbit.append(v)
            v=tuple(v[i] for i in perm)
        cardinal=len(orbit)
        d0,d1,d2=(sum(4-v[i] for v in orbit) for i in range(3))
        slack=sum(kinds[v] for v in orbit)
        updated=dict(states)
        for (m,a,b,c,s),count in states.items():
            while m+cardinal<=q and a+d0<=cap and b+d1<=cap and c+d2<=cap and s+slack<=4:
                m+=cardinal
                a+=d0
                b+=d1
                c+=d2
                s+=slack
                key=(m,a,b,c,s)
                updated[key]=updated.get(key,0)+count
        states=updated
    return sum(states.get((q,cap,cap,cap,s),0) for s in range(5))


def main():
    for (q,n,expected) in ((6,21,58),(9,29,1147),(12,37,3240)):
        counts=[fixed(q,n,p) for p in ((0,1,2),(1,0,2),(1,2,0))]
        weighted=counts[0]+3*counts[1]+2*counts[2]
        assert weighted==6*expected
        print(json.dumps(dict(q=q,n=n,identity_swap_cycle=counts,row_column_orbits=weighted//6)))
    core=[[int(c) for c in w] for w in (
        "1111222233000044445555","5555444433330022221111","032140321540325403")]
    # Unequal endpoint counts are also restored, with opposite block order.
    full=attach_edges(core,["404","044","034","440"],6)
    assert [[w.count(j) for w in full] for j in range(6,10)]==[
        [4,0,4],[0,4,4],[0,3,4],[4,4,0]]
    assert [lcs(a,b) for a,b in itertools.combinations(full,2)]==[4,4,4]
    print('edge_lift_ok')


if __name__=="__main__":
    main()
