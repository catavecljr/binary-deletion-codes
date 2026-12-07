"""Authenticate historical kernels and the six newest raw low-face decisions."""
from hashlib import sha256
from itertools import combinations
from pathlib import Path
from zipfile import ZipFile
import json

from match import columns,check_injection

HERE=Path(__file__).resolve().parent
LATEST='0020be38c2a318356af918f06d1957bf137da016'


def lcs(a,b):
    line=[0]*(len(b)+1)
    for x in a:
        prev=line.copy()
        for j,y in enumerate(b,1):line[j]=prev[j-1]+1 if x==y else max(prev[j],line[j-1])
    return line[-1]


def load_sources(repo,ci,hints=True):
    entries=json.loads((HERE/'archives.json').read_text())
    assert len(entries)==len({r['id'] for r in entries}) and all(r['run']>0 for r in entries)
    raw={};recent={};prefix={}
    for r in entries:
        path=repo/r['repo_path'] if 'repo_path' in r else ci/r['head']/r['archive']
        assert sha256(path.read_bytes()).hexdigest()==r['sha256']
        with ZipFile(path) as z:
            assert z.read('head.txt').decode().strip()==r['head']
            if 'repo_path' in r:
                old=path
                continue
            for tag in r['tags']:
                k=tag+'/result.json';v=json.loads(z.read(k))
                assert v['mode']=='word' and v['exit']==int(z.read(tag+'/solver.exit.txt'))
                if v['status']=='UNSAT':
                    assert v['exit']==20 and v['proof_exit']==int(z.read(tag+'/verify.exit.txt'))==0
                    assert b's VERIFIED' in z.read(tag+'/verify.stdout') and tag+'/solver.drat.gz' in z.namelist()
                else:
                    assert v['status']=='SAT' and v['exit']==10
                    p=columns(v['profile']);w=[tuple(ord(x)-48 for x in s) for s in v['words']]
                    assert all(0<=x<len(p) for s in w for x in s)
                    assert tuple(zip(*(tuple(s.count(i) for i in range(len(p))) for s in w)))==p
                    assert [lcs(a,b) for a,b in combinations(w,2)]==v['lcs'] and max(v['lcs'])<=4
                raw[r['head'],r['group'],k]=v
                if r['head']==LATEST:recent[int(r['group'].split('-')[-1])]=v
    assert [recent[i]['exit'] for i in range(6)]==[20,20,20,10,20,20]
    base=[];coupled=[]
    with ZipFile(old) as z:
        for l in (HERE/'kernels.jsonl').read_text().splitlines():
            obj=json.loads(l);q=obj['profile']
            if 'elementary' in obj:assert q=='444 444'
            elif 'index' in obj:
                src=obj['member']
                if src not in prefix:prefix[src]=z.read(src).splitlines()
                v=json.loads(prefix[src][obj['index']]);v=v.get('result',v)
                assert v['status']=='UNSAT' and v.get('core',v['profile'])==q
            else:
                v=raw[obj['head'],obj['group'],obj['member']]
                assert v['status']=='UNSAT' and v['profile']==q
                if obj['head'].startswith('b372'):coupled.append(columns(q))
            base.append(columns(q))
    cache={}
    if hints:
        for l in (HERE/'hints.jsonl').read_text().splitlines():
            q,i,rows,labels=json.loads(l);cs=columns(q)
            check_injection(base[i],cs,rows,labels);cache[cs]=False
    return base,coupled,cache,recent
