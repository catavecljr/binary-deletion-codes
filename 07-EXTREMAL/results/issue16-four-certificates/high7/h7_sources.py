"""Bind archived raw decisions and the historical word obstructions."""
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile
import json
from h7_match import columns


HERE=Path(__file__).resolve().parent


F1='f1cedd1a5ae236820d8fe928e06b39816d64cd31'


B3='b372ce85f1f29537ed24a12c126f91fdefeea352'


F5='f5730d7be12b51a92a85e102441162d4eda72d83'


DD='dd2553f1209d9935daa42e65671b99fc91d6eece'


PR20='1070186f7afada4890d12dfd5795687d1e2b6d5335c365af04be046a059cd6e8'


def negative(z,tag,filename):
    r=json.loads(z.read(tag+'/'+filename))
    assert r['status']=='UNSAT' and r['exit']==int(z.read(tag+'/solver.exit.txt'))==20
    assert r['proof_exit']==int(z.read(tag+'/verify.exit.txt'))==0
    assert b's VERIFIED' in z.read(tag+'/verify.stdout') and tag+'/solver.drat.gz' in z.namelist()
    return r['profile']


def load_archives(ci,repo):
    loc={}
    manifest=json.loads((HERE/'h7-review-archives.json').read_text())
    assert len({r['id'] for r in manifest})==len(manifest) and all(r['run']>0 for r in manifest)
    for r in manifest:
        if 'repo_path' in r:continue
        f=ci/r['head']/r['archive']
        assert sha256(f.read_bytes()).hexdigest()==r['sha256']
        z=ZipFile(f);assert z.read('head.txt').decode().strip()==r['head']
        for k in r['cases']:
            if r['head']==B3:
                prefix='case-'+str(k)
                loc[B3,k]=negative(z,prefix,'decision.json' if k>=42 else 'result.json')
            elif r['head']==F1:
                loc[F1,k]=negative(z,'seven-shared-'+str(k),'result.json')
            elif r['head']==F5:
                loc[F5,k]=negative(z,'probe','decision.json')
            else:
                assert r['head']==DD
                v=json.loads(z.read('coverage.jsonl').splitlines()[k])
                assert v['index']==k and v['status']=='UNSAT'
                assert (v['certificate']['status'],v['certificate']['mode'],v['certificate']['exit'],v['certificate']['proof_exit'])==('UNSAT','word',20,0)
                assert v['core']==v['certificate']['profile'];loc[DD,k]=v['core']
        z.close()
    stored,=[r for r in manifest if 'repo_path' in r]
    p=repo/stored['repo_path']
    assert sha256(p.read_bytes()).hexdigest()==stored['sha256']==PR20
    kernels=[]
    with ZipFile(p) as z:
        assert z.read('head.txt').decode().strip()=='1281d198d29968da6e874bc52c7ebb91dc967995'
        historical_members={}
        for line in (HERE/'h7-review-kernels.jsonl').read_text().splitlines():
            r=json.loads(line);q=r['profile'];source,i=r['source']
            if source.startswith('inputs/'):
                if source not in historical_members:historical_members[source]=z.read(source).splitlines()
                v=json.loads(historical_members[source][i]);v=v.get('result',v)
                assert v['status']=='UNSAT' and v.get('core',v['profile'])==q
            elif source=='first of two symbols':assert q=='444 444'
            elif source=='dd2553f:coverage.jsonl':assert loc[DD,i]==q
            else:assert source=='47693050286:seven-shared' and loc[F1,i]==q
            kernels.append(columns(q))
    end={str(k) if head==B3 else 'high7-4':columns(q) for (head,k),q in loc.items() if head in (B3,F5)}
    assert len(kernels)==53 and len(end)==13
    return kernels,end
