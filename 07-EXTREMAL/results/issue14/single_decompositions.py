from itertools import product
from pathlib import Path
import json,sys
from collections import defaultdict
base=Path(sys.argv[1]);rows=[]
for typ in ('113_2_', '133_0_'):
    items=[]
    for p in base.glob('**/case-'+typ+'*.stdout'):
        r=json.loads(p.read_text(encoding='utf-8-sig'));e=r['e'];items.extend((e,x,y,6*e+8-x-y) for x,y in r['length_pairs'])
    rows.append(sorted(set(items)))
al=defaultdict(list)
for (a,x,y,z),(b,u,v,w) in product(rows[0],repeat=2):
    al[(a+b,x+u,y+v,z,w)].append(((a,x,y,z),(b,u,v,w)))
result=[]
for (a,x,y,z),(b,u,v,w) in product(rows[1],repeat=2):
    for vs in al[(18-a-b,36-x,36-u,34-y-v,34-z-w)]:result.append((*vs,(a,x,y,z),(b,u,v,w)))
print(len(rows[0]),len(rows[1]),len(result),*result,sep='\n')
strong=(4,8,12,12)
weak1=(5,13,15,10)
weak2=(5,15,13,10)
assert set(result)=={(weak1,weak2,strong,strong),(weak2,weak1,strong,strong)}
