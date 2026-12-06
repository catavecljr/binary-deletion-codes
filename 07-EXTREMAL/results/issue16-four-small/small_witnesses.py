"""Recheck every finite small-alphabet quartet used as a lower bound."""

from collections import Counter
from itertools import combinations
import json
from four_frontier import lcs, make
from cross_letter import quartet


EXPLICIT={
    2:('000011','001010','001111','011000'),
    3:('0000112222','0210210210','1111220000','2222001111'),
    6:('333300001112425122','222545245040003333','111103030355554444','444455552221130211'),
    7:('22122511651553030303','33433444666600100111','00400646436452335252','55551111222666624444'),
}


def witness(q):
    if q in EXPLICIT:
        return tuple(tuple(map(int,row)) for row in EXPLICIT[q])
    if q%4==0:
        return make(q//4,0)['words']
    if q%4==1:
        f=q//4
        return quartet(f,(3,3,2,2,1,1)[f-1])['words']
    if q==11:
        rows=[list(w) for w in witness(9)]
        for i,j in ((0,1),(2,3)):
            new=9+i//2
            rows[i][:0]=[new]*4
            rows[j].extend([new]*4)
        return rows
    return make(q//4,q%4)['words']


if __name__=='__main__':
    for q in range(2,28):
        words=witness(q)
        lengths=list(map(len,words))
        pair=[lcs(a,b) for a,b in combinations(words,2)]
        mult=[max(Counter(w).values()) for w in words]
        assert len(set(lengths))==1 and min(lengths)>4 and max(pair)<=4 and max(mult)<=4
        assert set().union(*map(set,words))==set(range(q))
        print(json.dumps({'q':q,'n':lengths[0],'lengths':lengths,'maximum_multiplicity':mult,
                          'pair_lcs':pair,'words':words},separators=(',',':')))
