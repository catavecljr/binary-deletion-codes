"""Verify the finite four-row modules and the rational hull used in the density bound."""

from collections import Counter
from fractions import Fraction
from itertools import combinations
import json
from four_frontier import lcs, make


def shadows(row):
    layers=[{()}]+[set() for _ in range(5)]
    for a in row:
        for k in range(5,0,-1):
            layers[k].update(w+(a,) for w in layers[k-1])
    return layers[5]


def modules():
    return {
        0:[[] for _ in range(4)],
        1:[[0]*4 for _ in range(4)],
        2:[list(map(int,s)) for s in ('00001111','11110000','0101010','110011')],
        3:[list(map(int,s)) for s in ('000011112222','222211110000','010210210','11220011')],
        4:[list(map(int,s)) for s in ('0000222233331111','1111333322220000','23021302012','103103103')],
        12:make(3,0)['words'],
    }


if __name__=='__main__':
    nodes=[]
    for q,w in modules().items():
        pairs=[lcs(a,b) for a,b in combinations(w,2)]
        assert max(pairs)<=4 and all(max(Counter(row).values(),default=0)<=4 for row in w)
        assert set().union(*map(set,w))==set(range(q))
        all_shadows=list(map(shadows,w))
        assert all(a.isdisjoint(b) for a,b in combinations(all_shadows,2))
        total=sum(map(len,w))
        value=(Fraction(q,4),Fraction(total-8*q,4))
        nodes.append(value)
        print(json.dumps({'q':q,'total':total,'words':w,'lengths':list(map(len,w)),'pair_lcs':pairs,
                          'length5_counts':list(map(len,all_shadows)),'point':list(map(str,value))},separators=(',',':')))
    lines=[]
    for (x,y),(a,b) in zip(nodes,nodes[1:]):
        m=(b-y)/(a-x)
        lines.append((str(m),str(y-m*x)))
    assert lines==[('8','0'),('5','3/4'),('4','5/4'),('3','2'),('5/2','5/2')]
    print(json.dumps({'slope_and_intercept':lines}))
