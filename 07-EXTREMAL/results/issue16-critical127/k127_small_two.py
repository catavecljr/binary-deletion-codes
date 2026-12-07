"""Classify the possible L=2 partial cores at price slack at most one before word order."""
from collections import Counter
from itertools import combinations_with_replacement
from pathlib import Path
import argparse
import json

from k127_cases import INFO
from k127_embeddings import properties
from odd_unit_three import FACES,TYPES,partitions_with_shapes


def possibilities():
    cases=[]
    for h in range(1,5):
        for types in combinations_with_replacement(TYPES,h):
            gap=8-sum(INFO[t][0] for t in types)
            p=4-2*gap-sum(INFO[t][1] for t in types)
            if not 0<=gap<=2 or p not in (0,4):
                continue
            good=partitions_with_shapes([INFO[t][2] for t in types],gap)
            if good:
                cases.append((types,gap,p//4,good))
    return cases


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--out',type=Path,required=True)
    args=cli.parse_args()
    forms=possibilities()
    assert [s for s,r,p,sh in forms]==[('2224',),('1134','1134'),('1144',)*3,
                                        ('1144','1144','1244'),('1144',)*4]
    out=[]
    for types,gap,p,shapes in forms:
        if types==('1134','1134'):
            assert shapes==[(1,1,1,1)] and 7+7+4>12+4*p
            continue
        assert len(shapes)==1
        assert shapes[0]==((1,1,1,1) if len(types)==1 else (1,1))
        cols=[tuple(map(int,s)) for s in types]
        w=Counter()
        for t in types:
            for f,u in zip(FACES,INFO[t][2]):
                w[f]+=u
        low={f:((u+3)//4,(-u)%4) for f,u in w.items() if u}
        assert sum(g for e,g in low.values())==gap
        i=len(out)
        out.append(dict(i=i,graph=i,profile=i,**properties(cols,low,p)))
    args.out.write_text(''.join(json.dumps(x)+'\n' for x in out),encoding='utf8')
    print(json.dumps(dict(arithmetic=forms,cores=len(out))))
