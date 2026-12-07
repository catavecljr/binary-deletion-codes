"""Check the nine exceptional column charges and the exact integer onset families."""
from itertools import combinations, combinations_with_replacement
import json


def rank(v):
    x,y,z=sorted(v)
    return x*y if x+y+z>8 else y+2*x-2


def selected_charge(f,faces):
    g=sum(f)-8
    numbers=[0]*len(f)
    added=0
    for face in faces:
        added+=sum(f[i] for i in face)-8
        for i in face:
            numbers[i]+=1
    correction=sum(((d-1)*x)%4 for x,d in zip(f,numbers))
    return 4*(len(faces)-1)+5*(g-added)+correction


def main():
    pair=((0,2,3),(1,2,3))
    three=((0,3,4),(1,3,4),(2,3,4))
    exceptions={'1144':pair,'1234':((1,2,3),),'1244':pair,'1334':((1,2,3),),
                '1344':pair,'1444':pair,'2244':pair,'11144':three,'11244':three}
    rows=[]
    for h in (4,5,6):
        for f in combinations_with_replacement(range(1,5),h):
            g=sum(f)-8
            P=sum(rank(t) for t in combinations(f,3))
            d=P-4*g
            key=''.join(map(str,f))
            empty=selected_charge(f,())
            assert empty==4*(h-3+g)
            assert (empty>2*d)==(key in exceptions)
            if key in exceptions:
                four=selected_charge(f,exceptions[key])
                assert four<=2*d
                rows.append(dict(column=key,quarter_charge=four,rank_surplus=d))
    families={}
    for loss in range(10):
        ks=[k for k in range(5,121+15*loss)
            if k>27*loss and (5*k+loss)%8==0]
        for k in ks:
            s=(5*k+loss)//8
            assert 8*s//k==5 and s+1==(19*k+29)//30 and 27*s<17*k
        families[loss]=ks
    assert sum(map(len,families.values()))==80
    extra=[5,6,7,19,27,54]
    assert len(set(extra).union(*(set(v) for v in families.values())))==86
    print(json.dumps(dict(rows=rows,sharp_ks=families,previous_extra=extra)))


if __name__=='__main__':
    main()
