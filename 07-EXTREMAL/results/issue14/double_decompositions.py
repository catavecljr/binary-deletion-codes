from pathlib import Path
import json,sys
from itertools import product
from collections import defaultdict,Counter
E=Path(sys.argv[1]);
def board(s,z):
    opts=set()
    for p in E.glob('**/case-'+s+'_*.stdout'):
        if not p.name[len('case-'+s+'_'):-7].isdigit():continue
        row=json.loads(p.read_text(encoding='utf-8-sig')); e=row['e'];opts.update((e,x,y,6*e+z-x-y) for x,y in row['length_pairs'])
    return sorted(opts)

def go(mixed):
    dirs=('113_123_0','113_123_0','133_133_0','133_233_0') if mixed else ('113_113_1','113_113_1','133_133_0','133_133_0')
    z=(8,8,7,6) if mixed else (8,8,7,7);b=[board(k,v) for k,v in zip(dirs,z)]; c={}
    priv=(2,3 if mixed else 2,6,6)
    left=defaultdict(list)
    for p,q in product(*b[:2]):
        i,x,y,z=p;j,a,s,t=q;left[(i+j,x+a,y+s,z,t)].append((p,q))
    out=[]
    for r in range(4):
        for d in product(range(r+1),repeat=4):
            if sum(d)!=2*r:continue
            t=tuple(37-3*e-w for e,w in zip(d,priv));
            for p,q in product(*b[2:]):
                h,x,y,z=p;i,a,s,bq=q
                for l in left[(17-r-i-h,t[0]-x,t[1]-a,t[2]-y-s,t[3]-z-bq)]:out.append((l[0],l[1],p,q))
    print('mixed',mixed,'board pool sizes',list(map(len,b)),'complete',len(set(out)),'strong e',Counter((p[0],q[0]) for a,b,p,q in set(out)))
    return sorted(set(out))
if __name__=='__main__':
    for mixed in (False,True):
        r=go(mixed);print('strong shapes',Counter((p,q) for a,b,p,q in r).most_common(12))
