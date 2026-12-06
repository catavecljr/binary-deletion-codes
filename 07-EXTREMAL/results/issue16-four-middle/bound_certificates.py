"""Audit the entire small-subalphabet bound table using fixed integer duals."""

import argparse
from itertools import combinations, combinations_with_replacement, product
import json
from pathlib import Path
import re
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'issue16-four-small'))
from q16_reduction import charges


DUALS = {
    # multiplier*sum(c) <= constant + r + h0*H0 + ... + h3*H3
    '10-11':(10,98,1,0,0,0,6),
    '12-15':(10,96,1,0,0,2,4),
    '16-19':(8,72,1,0,0,4,0),
}


def binary_bound():
    words=[s for s in product(range(2),repeat=7) if max(s.count(0),s.count(1))<=4]
    masks=[]
    for s in words:
        seen=set(tuple(s[i] for i in sub) for sub in combinations(range(7),5))
        masks.append(seen)
    neighbors=[{j for j in range(i+1,len(words)) if masks[i].isdisjoint(masks[j])}
               for i in range(len(words))]
    edges=triangles=four=0
    for i,ns in enumerate(neighbors):
        for j in ns:
            edges+=1
            for k in ns & neighbors[j]:
                triangles+=1
                four+=len(ns & neighbors[j] & neighbors[k])
    assert len(words)==70 and four==0
    return dict(vertices=len(words),edges=edges,triangles=triangles,four_cliques=four)


def audit(source):
    binary=binary_bound()
    tested=[0,4,6,6+4,12,15,18,22,25,28]
    checks=[]
    for name,(d,a,*w) in DUALS.items():
        slacks={}
        for c in combinations_with_replacement(range(5),4):
            extra=sum(weight*cost for weight,cost in zip(w,charges(c)))
            slacks[''.join(map(str,c))]=a+extra-d*sum(c)
        assert len(slacks)==70 and min(slacks.values())==0
        budget=sum(weight*cap for weight,cap in zip(w,(256,64,36,16,4)))
        lo,hi=map(int,name.split('-'))
        bound=[(a*q+budget)//(4*d) for q in range(lo,hi+1)]
        tested.extend(bound)
        checks.append(dict(q=[lo,hi],coefficients=[d,a,*w],slacks=slacks,
                           four_row_residual_budget=budget,upper=bound))
    cpp=source.read_text(encoding='utf8')
    def table(name):
        m=re.search(r'const vector<int> '+name+r'=\{([^}]+)\}',cpp)
        assert m
        return list(map(int,m[1].split(',')))
    assert tested==table('four_bounds')
    triples=[0,4,7,11,14,16,20,22,26,29,31]
    assert triples==table('triple_bounds')
    return dict(binary_four_word_test=binary,ternary_equal_bounds=triples,
                four_row_bounds=tested,duals=checks)


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--source',type=Path,default=Path(__file__).with_name('lift_faces.cpp'))
    ap.add_argument('--output',type=Path)
    a=ap.parse_args();data=audit(a.source)
    if a.output:
        a.output.write_text(json.dumps(data,indent=2)+'\n',encoding='ascii')
    print(json.dumps({k:v for k,v in data.items() if k!='duals'}))
