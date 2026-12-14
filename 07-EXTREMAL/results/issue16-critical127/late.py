"""Only proofs with solve=20 but no verified check, and genuinely undecided prefixes."""
import gzip, json, os, shutil, sys
from collections import Counter
from hashlib import file_digest
from pathlib import Path
from zipfile import ZipFile

import residual

here=Path(__file__).resolve().parent
out=Path('evidence')
previous='2e64989d5c8e708bd09e0ea2a4788702bd4360e8'
head=os.environ['GITHUB_SHA']
records=json.loads((here/'late-sources.json').read_bytes())
def plan():
    residual.plan()
    universe=json.loads((out/'selection.json').read_bytes())['probes']
    assert set(records)<=set(universe)
    counts=Counter(x['status'] for x in records.values())
    assert counts=={'PROOF_NOT_VERIFIED':5}
    parents={};orbits={};jobs=[]
    for tag,x in sorted(records.items(),key=lambda row:(row[1]['status']=='UNKNOWN',row[1]['size'])):
        assert x['head']==previous and x['tag']==tag
        if x['status']=='PROOF_NOT_VERIFIED':
            assert x['solver_exit']==20
            jobs.append(tag)
            parents[tag]=[tag]
            continue
    assert len(set(jobs))==len(jobs)
    data=dict(head=head,prior=previous,probes=jobs,parents=parents,orbits=orbits)
    (out/'selection.json').write_text(json.dumps(data)+'\n')
    print('late proofs',jobs)

def unpack(tag):
    rec=records[tag]
    path=Path('original.zip')
    with path.open('rb') as f:assert file_digest(f,'sha256').hexdigest()==rec['digest']
    with ZipFile(path) as z:
        assert z.read('head.txt').decode().strip()==previous
        assert z.read('tag.txt').decode().strip()==tag
        assert z.read('core.jsonl')==(out/'core.jsonl').read_bytes()
        result=json.loads(z.read('result.json'))
        assert all(rec[k]==v for k,v in result.items())
        assert int(z.read('solve.exit.txt'))==20 and result['status']=='PROOF_NOT_VERIFIED'
        assert json.loads(z.read('encode.stdout'))['sha256']==rec['physical_cnf']
        sums={}
        for row in z.read('SHA256SUMS').decode().splitlines():
            dg,name=row.split(maxsplit=1);name=name.removeprefix('./')
            with z.open(name) as src:assert file_digest(src,'sha256').hexdigest()==dg
            sums[name]=dg
        for name in ['proof.drat','instance.cnf']:
            assert name+'.gz' in sums
            with z.open(name+'.gz') as blob,gzip.GzipFile(fileobj=blob) as src,open(name,'wb') as dst:
                shutil.copyfileobj(src,dst,1<<20)
        for n in ('encode.stdout','solve.exit.txt','solve.command.txt','proof-hash.stdout','check.exit.txt','check.command.txt','programs.stdout'):
            (out/('prior-'+n)).write_bytes(z.read(n))
        (out/'prior-verdict.txt').write_bytes(z.read('check.stdout')[-3000:])
        print(tag,rec['id'],rec['digest'],rec['physical_cnf'])

def collect():
    sel=json.loads(Path('inputs/selection.json').read_bytes())
    assert sel['head']==head and sel['prior']==previous
    results={}
    for tag in sel['probes']:
        p=Path('briefs')/f'late127-brief-{tag}-{head}'
        x=json.loads((p/'result.json').read_bytes())
        assert x['tag']==tag and x['head']==head
        assert x['solver_exit']==int((p/'solve.exit.txt').read_bytes())
        assert x['physical_cnf']==json.loads((p/'encode.stdout').read_bytes())['sha256']
        if tag in records:assert x['physical_cnf']==records[tag]['physical_cnf'] and x['solver_exit']==20
        if x['status']=='UNSAT':
            assert x['solver_exit']==20 and int((p/'check.exit.txt').read_bytes())==0
            assert (p/'verdict.stdout').read_text().strip()=='s VERIFIED'
        else:assert x['status'] in {'UNKNOWN','PROOF_NOT_VERIFIED','RELAXATION_SAT'}
        results[tag]=x
    remaining={t:[c for c in children if results[c]['status']!='UNSAT'] for t,children in sel['parents'].items()}
    assert set(remaining)==set(records)
    data=dict(head=head,prior=previous,records=results,remaining=remaining)
    (out/'result.json').write_text(json.dumps(data)+'\n')
    print(Counter(x['status'] for x in results.values()),remaining)

if __name__=='__main__':
    if sys.argv[1]=='plan':plan()
    elif sys.argv[1]=='unpack':unpack(sys.argv[2])
    elif sys.argv[1]=='collect':collect()
    else:raise ValueError(sys.argv[1])
