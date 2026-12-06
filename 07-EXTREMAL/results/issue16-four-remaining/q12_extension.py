"""Verify all twelve marked permutations for one increment per row of every support-three (12,34) optimum."""

from argparse import ArgumentParser
from itertools import permutations,product
import json
from pathlib import Path
import sys


def canonical(cols):
    return min(tuple(sorted(tuple(c[i] for i in pm) for c in cols)) for pm in permutations(range(4)))


def main():
    a=ArgumentParser(description=__doc__);a.add_argument('three',type=Path);a.add_argument('ledger',type=Path);args=a.parse_args()
    sys.path.insert(0,str(args.three.resolve()))
    from q9_search import embedding,fmt,profile
    core=profile('444 344 414')
    all_tables=set()
    for sh in ((1,0,3,2),(1,2,3,0)):
        for full in product((False,True),repeat=4):
            cols=[]
            for d in range(4):
                for j,weak in enumerate((3,3,4)):
                    promoted=j==(2 if full[d] else 0)
                    cols.append(tuple(int(promoted) if i==d else weak if sh[d]==i else 4 for i in range(4)))
            all_tables.add(canonical(cols))
    assert len(all_tables)==12
    audit=[];open_rows=[]
    for table in sorted(all_tables):
        rec=dict(table=fmt(table))
        for d in range(4):
            face=tuple(tuple(c[i] for i in range(4) if i!=d) for c in table)
            hit=embedding(core,face)
            if hit:
                p,j=hit;active=[i for i in range(4) if i!=d]
                rec.update(core=fmt(core),rows=[active[i] for i in p],columns=j)
                assert all(core[x][y]<=table[j[x]][rec['rows'][y]] for x in range(3) for y in range(3))
                break
        else:open_rows.append(rec['table'])
        audit.append(rec)
    assert open_rows==['0344 0444 1344 3044 3144 4044 4403 4404 4413 4430 4431 4440']
    args.ledger.write_text(json.dumps(audit,indent=2)+'\n',encoding='ascii')
    print(json.dumps(dict(cases=12,excluded=11,remaining=open_rows)))


if __name__=='__main__':main()
