"""Independently join signed cover and orientation ledgers and return every injection."""

import argparse
from collections import Counter
import gzip
from hashlib import sha256
from itertools import combinations, permutations
import json
from pathlib import Path
import re
from zipfile import ZipFile

PIN='f1cedd1a5ae236820d8fe928e06b39816d64cd31'
SPECS={12:(36,4564,'enumerate'),14:(41,493,'fourteen'),17:(48,863,'seventeen')}


def digest(stream):
    h=sha256()
    while block:=stream.read(1<<16):h.update(block)
    return h.hexdigest()


def inventory(z):
    listed=set()
    for raw in z.read('SHA256SUMS').decode().splitlines():
        expected,name=raw.split('  ./',1)
        assert name not in listed
        with z.open(name) as f:assert digest(f)==expected,(z.filename,name)
        listed.add(name)
    assert listed==set(z.namelist())-{'SHA256SUMS'}
    assert z.read('head.txt').decode().strip()==PIN


def exit_code(z,name):return int(z.read(name).strip())


def parse(s):return tuple(tuple(map(int,c)) for c in s.split())


def inject(small,big):
    # Return actual row indices and actual alphabet indices of the four-word
    # input. This matcher uses static neighbors and backtracks on occupied labels.
    for p in permutations(range(4),3):
        domains=[[j for j,c in enumerate(big) if all(a[i]<=c[p[i]] for i in range(3))] for a in small]
        if any(not d for d in domains):continue
        order=sorted(range(len(small)),key=lambda i:len(domains[i]));mapping=[-1]*len(small)
        def pick(k,used):
            if k==len(order):return True
            i=order[k]
            for j in domains[i]:
                if j not in used:
                    mapping[i]=j
                    if pick(k+1,used|{j}):return True
            return False
        if pick(0,set()):
            assert len(set(mapping))==len(small)
            assert all(a[i]<=big[j][p[i]] for a,j in zip(small,mapping) for i in range(3))
            return list(p),mapping
    return None


def lcs(a,b):
    prev=[0]*(len(b)+1)
    for x in a:
        row=[0]
        for i,y in enumerate(b):row.append(prev[i]+1 if x==y else max(row[-1],prev[i+1]))
        prev=row
    return prev[-1]


def check_words(profile,words):
    cols=parse(profile)
    assert all([w.count(chr(48+j)) for j in range(len(cols))]==[c[r] for c in cols] for r,w in enumerate(words))
    assert all(len(w)==sum(c[r] for c in cols) for r,w in enumerate(words))
    assert all(lcs(a,b)<=4 for a,b in combinations(words,2))


def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('archives',type=Path)
    ap.add_argument('--output',type=Path,required=True);args=ap.parse_args()
    tables={q:set() for q in SPECS};parts={q:[] for q in SPECS};cover={};hashes={};plan=None
    for kind,count in [('orient',12),('cover',8)]:
        for part in range(count):
            path=args.archives/f'middle-{kind}-{part}-{PIN}.zip'
            with path.open('rb') as f:hashes[path.name]=digest(f)
            with ZipFile(path) as z:
                inventory(z)
                if kind=='orient':
                    for q,(n,total,name) in SPECS.items():
                        assert exit_code(z,name+'.exit.txt')==0
                        command=z.read(name+'.command.txt').decode().split()
                        assert command[1:3]==[str(q),str(n)] and command[-3:-1]==[str(part),'12']
                        m=re.fullmatch(r'q=(\d+) n=(\d+) part=(\d+) parts=(\d+) histograms=(\d+) oriented_leaves=(\d+) final_orbits=(\d+)',z.read(name+'.stderr').decode().strip())
                        assert m;qq,nn,pp,pc,hist,leaves,orbits=map(int,m.groups())
                        assert (qq,nn,pp,pc,hist)==(q,n,part,12,(total-1-part)//12+1)
                        batch=[' '.join(s.split()) for s in z.read(name+'.stdout').decode().splitlines() if s.strip()]
                        assert len(batch)==len(set(batch))==orbits and not tables[q].intersection(batch)
                        for s in batch:
                            cols=parse(s);assert len(cols)==q and all(sum(c[i] for c in cols)==n for i in range(4))
                        tables[q].update(batch);parts[q].append([hist,leaves,orbits])
                    continue
                assert exit_code(z,'solve.exit.txt')==0
                current=json.loads(z.read('plan.json'))
                if plan is None:plan=current
                else:assert plan==current
                for index in range(part,len(plan['tasks']),8):
                    folder=f'case-{index}/';rec=json.loads(z.read(folder+'result.json'))
                    assert rec['profile']==plan['tasks'][index]['profile'] and rec['mode']=='word'
                    assert rec['exit']==exit_code(z,folder+'solver.exit.txt') and exit_code(z,folder+'encode.exit.txt')==0
                    with z.open(folder+'instance.cnf.gz') as data,gzip.GzipFile(fileobj=data) as raw:assert digest(raw)==rec['sha256']
                    if rec['status']=='UNSAT':
                        assert rec['exit']==20 and rec['proof_exit']==exit_code(z,folder+'verify.exit.txt')==0
                        assert b's VERIFIED' in z.read(folder+'verify.stdout')
                        with z.open(folder+'solver.drat.gz') as data,gzip.GzipFile(fileobj=data) as raw:assert digest(raw)==rec['proof']['sha256']
                    else:
                        assert rec['status']=='SAT' and rec['exit']==10 and exit_code(z,folder+'decode.exit.txt')==0
                        check_words(rec['profile'],rec['words'])
                    cover[index]=rec
    assert sorted(cover)==list(range(20))
    groups={}
    for q,spectra in tables.items():
        assert plan['scopes'][str(q)]['tables']==len(spectra)
        evidence=[];left=[]
        for s in sorted(spectra):
            hits=[]
            for i,r in sorted(cover.items()):
                if r['status']!='UNSAT':continue
                fit=inject(parse(r['profile']),parse(s))
                if fit:hits.append(dict(case=i,rows=fit[0],column_injection=fit[1]))
            if not hits:left.append(s)
            evidence.append(dict(table=s,all_first_batch_exclusions=hits))
        groups[q]=dict(total=len(spectra),excluded=len(spectra)-len(left),remaining=left,table_evidence=evidence,
                       aggregate_shard_counts=list(map(sum,zip(*parts[q]))))
    data=dict(head=PIN,archives=hashes,word_queries=cover,parameters=groups)
    args.output.write_text(json.dumps(data,indent=2)+'\n',encoding='ascii')
    print(json.dumps({q:{'total':a['total'],'excluded':a['excluded'],'remaining':len(a['remaining']),
                         'shard_counts':a['aggregate_shard_counts']} for q,a in groups.items()}))


if __name__=='__main__':main()
