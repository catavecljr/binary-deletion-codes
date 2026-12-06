"""Verify the support-at-most-three endpoints and the q=19 conditional construction."""

import argparse
from collections import Counter
import gzip
from hashlib import sha256
from itertools import combinations, combinations_with_replacement, permutations, product
import json
from math import prod
from pathlib import Path
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent


def B(f):
    return sum(min(f,2*t-1) for t in range(1,5))


def lcs(a,b):
    dp=[0]*(len(b)+1)
    for x in a:
        diag=0
        for j,y in enumerate(b,1):
            old=dp[j]
            dp[j]=diag+1 if x==y else max(dp[j],dp[j-1])
            diag=old
    return dp[-1]


def verify(w,q,n):
    assert len(w)==4 and all(len(s)==n for s in w)
    letters=set().union(*(set(s) for s in w))
    assert len(letters)<=q and all(sum(x in s for s in w)<=3 for x in letters)
    assert all(max(Counter(s).values())<=4 for s in w)
    assert max(lcs(a,b) for a,b in combinations(w,2))<=4


def allocations(q,n):
    rows=[]
    for fs in combinations_with_replacement(range(q-(n+3)//4+1),4):
        e=q-sum(fs)
        room=8*q+sum(map(B,fs))-4*n
        if e>=0 and room>=0:
            rows.append((fs,e,room))
    return rows


def orbit(cols):
    return min(tuple(sorted(tuple(c[i] for i in p) for c in cols)) for p in permutations(range(3)))


def check_odd_ledger(negatives):
    inputs={}
    for name in ('face-odd-cases.json','q15-companions.json'):
        for r in json.loads((HERE/name).read_text()):
            key=(r['f'],*r['lengths'])
            for c in r['certificates']:
                if 'core' in c:
                    assert c['core'] in negatives
                    a=c['core'].split(); b=c['profile'].split()
                    perm=c['rows']; cols=c['columns']
                    assert sorted(perm)==[0,1,2] and len(cols)==len(set(cols))==len(a)
                    assert all(x[i]<=b[at][perm[i]] for x,at in zip(a,cols) for i in range(3))
            inputs[key]=r['open']
    assert inputs[4,13,14,16]==inputs[4,14,14,15]==inputs[5,17,17,19]==[]
    core='333 344 344 444'
    assert inputs[4,13,15,15]==[core] and inputs[5,15,19,19]==['244 '+core]


def check_q19(arc):
    head='ad13611bb617b2bf5d8894de3fdd968a5a6d0943'
    assert sha256(arc.read_bytes()).hexdigest()=='0010636af6855750f8a3e0af2586e26b6b60458547a791c9873f4ce39e5f410e'
    with ZipFile(arc) as z:
        assert z.read('head.txt').decode().strip()==head
        inventory={}
        for line in z.read('SHA256SUMS').decode().splitlines():
            digest,name=line.split(maxsplit=1)
            inventory[name.lstrip('*').removeprefix('./')]=digest
        expected={n for n in z.namelist() if n!='SHA256SUMS' and not n.endswith('/')}
        assert set(inventory)==expected
        assert all(sha256(z.read(n)).hexdigest()==t for n,t in inventory.items())
        r=json.loads(z.read('q19-face/result.json'))
        assert (r['profile'],r['mode'],r['status'],r['exit'],r['proof_exit'])==('333 344 344 444','word','UNSAT',20,0)
        for short,value in (('encode',0),('solver',20),('verify',0)):
            assert int(z.read('q19-face/'+short+'.exit.txt'))==value
        for name,digest in (('instance.cnf',r['sha256']),('solver.drat',r['proof']['sha256'])):
            assert sha256(gzip.decompress(z.read('q19-face/'+name+'.gz'))).hexdigest()==digest
        return r


def make_if_sat(short,tool_dir):
    import sys
    sys.path.insert(0,str(tool_dir.resolve()))
    from four_frontier import face
    target='333 344 344 444'.split()
    assert all(len(w)==sum(int(c[i]) for c in target) and
               all(w.count(str(j))==int(c[i]) for j,c in enumerate(target)) for i,w in enumerate(short))
    assert max(lcs(a,b) for a,b in combinations(short,2))<=4
    specs=[(4,1,short),(4,2,None),(5,1,None),(6,0,None)]
    slots=[[] for _ in range(4)]
    offset=0
    for d,(f,short_row,source) in enumerate(specs):
        rows=[j for j in range(4) if j!=d]
        if source is None:
            u,v,w=face(f,0)
            source=[w,u,v]
        actual=[short_row]+[i for i in rows if i!=short_row]
        for i,s in zip(actual, source):
            order=prod(i-j for j in rows if j!=i)
            slots[i].append((order,[offset+int(x) for x in s]))
        offset+=f
    full=[[x for _,s in sorted(slots[i]) for x in s] for i in range(4)]
    verify(full,19,51)
    return full


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cores',type=Path,required=True)
    p.add_argument('--q19-archive',type=Path,required=True)
    p.add_argument('--sat',nargs=3,help='three decoded words for 333 344 344 444')
    p.add_argument('--grid',type=Path)
    a=p.parse_args()
    check_odd_ledger(set(a.cores.read_text().splitlines()))
    check_q19(a.q19_archive)
    expected={2:4,3:8,4:12,5:12,6:16,7:20,8:23,9:24,10:28,11:31,12:34,13:36,
              14:38,15:40,16:44,17:46,18:48,19:50,20:54,21:55}
    witnesses={}
    for f in ('support3-even.jsonl','support3-more.jsonl','support3-constructions.jsonl'):
        for line in (HERE/f).read_text().splitlines():
            r=json.loads(line)
            if 'words' in r:
                verify(r['words'],r['q'],r['n'])
                witnesses[r['q']]=max(r['n'],witnesses.get(r['q'],0))
    assert witnesses==expected
    a15=allocations(15,41)
    assert a15==[((3,3,4,4),1,0),((3,4,4,4),0,2)]
    a19=allocations(19,51)
    assert a19==[((3,4,6,6),0,0),((3,5,5,5),1,0),((3,5,5,6),0,1),
                 ((4,4,5,5),1,0),((4,4,5,6),0,1),((4,5,5,5),0,2)]
    assert allocations(21,56)==[((4,5,5,7),0,0),((4,5,6,6),0,0),((5,5,5,5),1,0),((5,5,5,6),0,1)]
    for q in (14,18):
        target=(8*q+sum(B(q//4+(i<q%4)) for i in range(4)))//4
        assert all(e==room==0 and set(fs)<={3,4,5} for fs,e,room in allocations(q,target))
    for q,n in expected.items():
        gain=sum(B(q//4+(i<q%4)) for i in range(4))
        total=(8*q+gain)//4
        upper=min(total,4*(3*q//4))
        print(q,n,upper)
    if a.sat:
        assert a.grid
        print(json.dumps(make_if_sat(a.sat,a.grid)))


if __name__=='__main__':
    main()
