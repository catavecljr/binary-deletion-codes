"""Check the complete possible placements of positive rank and column slack."""
from collections import Counter
from itertools import product
import json
from pathlib import Path
import sys

here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/"issue16-critical73"))
from odd_unit_three import TYPES,options


def check():
    costs={kind:options(kind)[:2] for kind in TYPES}
    assert costs=={"1134":(4,0),"1144":(2,0),"1224":(6,4),"1234":(5,2),
                   "1244":(4,4),"1334":(6,4),"2224":(8,4),"2234":(8,4)}
    hist=Counter()
    for rank in range(3):
        for unit in range(2):
            for size in range(3):
                for cols in product((k for k in TYPES if costs[k][1]),repeat=size):
                    if 2*rank+4*unit+sum(costs[k][1] for k in cols)!=4:continue
                    # At most two tokens exist. Two labelled locations realize every
                    # possible partition into nonempty locations after renaming.
                    tokens=[1]*rank+[costs[k][0] for k in cols]
                    assert len(tokens)<=2
                    for sites in product(range(2),repeat=len(tokens)):
                        if any(sum(x for x,j in zip(tokens,sites) if j==i)%2 for i in range(2)):continue
                        assert len(set(sites))<=1
                        hist[f"R={rank},P={unit},columns={','.join(cols)}"]+=1
    assert len(hist)==9
    for total in range(8):
        for left in range(total+1):
            assert int(left>3)+int(total-left>3)<=1
    return dict(high_charges=costs,placements=hist,integer_carry=7,ordinary_row_cap=3)

if __name__=="__main__":
    print(json.dumps(check(),sort_keys=True))
