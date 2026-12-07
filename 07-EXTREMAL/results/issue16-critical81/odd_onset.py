"""Classify the high profiles within one unit of the projected-price bound."""
from itertools import combinations, combinations_with_replacement
from projected_price import rank,selected_charge
import json


def near_types():
    result={}
    for h in range(4,8):
        for f in combinations_with_replacement(range(1,5),h):
            faces=list(combinations(range(h),3))
            D=sum(rank(tuple(f[i] for i in t)) for t in faces)-4*(sum(f)-8)
            quarter=selected_charge(f,())
            if 2*D-quarter>4:continue
            for size in range(1,4):
                for pick in combinations(faces,size):quarter=min(quarter,selected_charge(f,pick))
            if 2*D-quarter<=4:result[''.join(map(str,f))]=[D,2*D-quarter]
    return result


if __name__=='__main__':
    types=near_types()
    assert {f for f,(D,slack) in types.items() if slack==0}=={'1134','1144','11134'}
    assert {f for f,(D,slack) in types.items() if slack==2}=={'1234'}
    assert {f for f,(D,slack) in types.items() if slack==4}=={'1224','1244','1334','2224','2234'}
    for f in ('1134','11134'):
        col=tuple(map(int,f));assert 2*types[f][0]==selected_charge(col,())
    bases=[]
    for f in combinations_with_replacement(range(1,5),7):
        bases.append(sum(rank(t) for t in combinations(f,3))-6*sum(f)-2*len(f)+54)
    assert min(bases)==12
    print(json.dumps(dict(types=types,seven_support_empty_margin=min(bases),
                          excluded_11134_quarter_cost=10+10,available_at_slack1=15+4)))
