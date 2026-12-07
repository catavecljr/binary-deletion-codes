"""Test shared unrestricted row orders for the two saturated q20 frequency lifts."""
import argparse
from pathlib import Path
import json
import sys

def profile(case):
    short=[(1,0,3,2),(1,2,3,0)][case]
    cols=[(2,2,2,2)]
    for face,owner in enumerate(short):
        for low in (2,2,3,3,4):
            cols.append(tuple(0 if i==face else low if i==owner else 4 for i in range(4)))
    assert len(cols)==21 and tuple(map(sum,zip(*cols)))==(56,)*4
    return " ".join("".join(map(str,c)) for c in cols)

def search(p,results,bans):
    sys.path[:0]=[str(results/"issue16-four-remaining/h6-next"),str(results/"issue16-four-remaining")]
    from match import columns,Target,check_injection
    big=columns(p)
    words=Target(big)
    for small,origin in bans.items():
        m=words.embedding(columns(small))
        if m:
            check_injection(columns(small),big,*m)
            return dict(status="KNOWN_PROJECTION",profile=p,sub=small,rows=m[0],labels=m[1],origin=origin)
    raise ValueError("Missing source projection for the specified saturated frequency lift")

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("results",type=Path)
    p.add_argument("bans",type=Path)
    p.add_argument("case",type=int,choices=[0,1])
    a=p.parse_args()
    print(json.dumps(search(profile(a.case),a.results,json.loads(a.bans.read_bytes()))))
