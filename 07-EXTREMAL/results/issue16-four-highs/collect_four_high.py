"""Verify a universal-count shard or unite a complete set of independently checked shards."""
import argparse
from collections import Counter
from hashlib import sha256
from itertools import combinations
import json
from math import gcd
from pathlib import Path
import re


def orbit_count():
    types=[((1,1,1,1),1),((2,1,1),6),((2,2),3),((3,1),8),((4,),6)]
    return sum(v*w*4**sum(gcd(a,b) for a in x for b in y) for x,v in types for y,w in types)//576


def normalize(tables):
    return ''.join(s+'\n' for s in sorted(tables)).encode()


def shard(a):
    out=a.output
    line=(out/'caps.stderr').read_text().strip()
    match=re.fullmatch(r'shard=(\d+)/(\d+) orbits=(\d+) small=(\d+) binary=(\d+) face_upper=(\d+) viable_high=(\d+) size_orbits=(\d+)',line)
    assert match,line
    idx,num,orbits,small,binary,upper,viable,oriented_sizes=map(int,match.groups())
    assert (idx,num)==(a.shard,a.parts)
    stages={}
    previous=oriented_sizes
    for stage in ('lengths','rigid','spectra'):
        r=json.loads((out/(stage+'.json')).read_text())
        assert (r['q'],r['h'])==(a.q,4)
        assert r['counts'].get('sizes',0)==previous
        previous=r['surviving_sizes']
        stages[stage]=previous
    tables=(out/'tables.txt').read_text().splitlines()
    assert len(tables)==len(set(tables))==r['tables']
    n=35 if a.q==12 else 40
    for line in tables:
        cols=[tuple(map(int,c)) for c in line.split()]
        assert len(cols)==a.q and all(len(c)==4 and min(c)>=0 and max(c)<=4 for c in cols)
        assert sum(min(c)>0 for c in cols)==4 and tuple(map(sum,zip(*cols)))==(n,)*4
    for label in ('compile','caps','lengths','rigid','spectra'):
        assert int((out/(label+'.exit.txt')).read_text())==0
    record=dict(q=a.q,n=n,shard=idx,parts=num,head=(out/'head.txt').read_text().strip(),
        orbits=orbits,small=small,binary=binary,face_upper=upper,viable_high=viable,
        size_orbits=oriented_sizes,stages=stages,tables=len(tables),hash=sha256(normalize(tables)).hexdigest())
    (out/'four-high-shard.json').write_text(json.dumps(record,indent=2)+'\n')
    print(json.dumps(record))


def collect(a):
    reports=sorted(a.inputs.rglob('four-high-shard.json'))
    indexed={}
    common=None
    tables=set()
    count=Counter()
    for path in reports:
        r=json.loads(path.read_text())
        if r['q']!=a.q:
            continue
        assert r['parts']==a.parts and r['shard'] not in indexed
        assert re.fullmatch('[0-9a-f]{40}',r['head'])
        if common is None:common=r['head']
        assert common==r['head']
        indexed[r['shard']]=r
        got=(path.parent/'tables.txt').read_text().splitlines()
        assert len(got)==r['tables'] and sha256(normalize(got)).hexdigest()==r['hash']
        assert not tables.intersection(got)
        tables.update(got)
        count.update({k:r[k] for k in ('orbits','small','binary','face_upper','viable_high','size_orbits','tables')})
        count.update(r['stages'])
    assert set(indexed)==set(range(a.parts))
    assert count['orbits']==orbit_count()==7880456
    a.output.mkdir(parents=True,exist_ok=True)
    (a.output/'all-tables.txt').write_bytes(normalize(tables))
    receipt=dict(head=common,q=a.q,parts=a.parts,counts=count,
                 table_hash=sha256(normalize(tables)).hexdigest(),shards=[indexed[i] for i in range(a.parts)])
    (a.output/'summary.json').write_text(json.dumps(receipt,indent=2)+'\n')
    print(json.dumps(dict(head=common,q=a.q,parts=a.parts,counts=count,sha256=receipt['table_hash'])))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('mode',choices=['shard','collect'])
    p.add_argument('q',type=int,choices=[12,14])
    p.add_argument('parts',type=int)
    p.add_argument('output',type=Path)
    p.add_argument('--shard',type=int)
    p.add_argument('--inputs',type=Path)
    a=p.parse_args()
    if a.mode=='shard':
        if a.shard is None:p.error('missing --shard')
        shard(a)
    else:
        if a.inputs is None:p.error('missing --inputs')
        collect(a)
