from pathlib import Path
from zipfile import ZipFile
from hashlib import sha256
from collections import Counter
import io, json, os, subprocess, sys
here=Path(__file__).resolve().parent
out=Path('evidence')
previous="39fc10ce74fafadf8723dfa399d7d03e10463a7e"
head=os.environ["GITHUB_SHA"]
records=json.loads((here/'deeper-inputs.json').read_bytes())

def archive(aid,digest):
    cmd=['gh','api','repos/catavecljr/binary-deletion-codes/actions/artifacts/%d/zip'%aid]
    for _ in range(3):
        r=subprocess.run(cmd,capture_output=True)
        print(cmd,r.returncode,sha256(r.stdout).hexdigest(),flush=True)
        if r.returncode==0 and sha256(r.stdout).hexdigest()==digest:return ZipFile(io.BytesIO(r.stdout))
    raise ValueError(aid)

def plan():
    with archive(16718874253,'774bc420c9a5fbb622ec02c39563ba9972a640201357a6c1309e4dacda1c95e7') as z:
        sel=json.loads(z.read('selection.json'))
        assert sel['head']==previous and int(z.read('plan.exit.txt'))==0
        assert set(records)<=set(sel['probes'])
        jobs=[];parents={}
        for tag,a in records.items():
            with archive(a['id'],a['digest']) as old:
                t=json.loads(old.read('result.json'))
                assert t==a['result'] and t['head']==previous and t['tag']==tag
                assert t['solver_exit']==int(old.read('solve.exit.txt'))
                assert t['physical_cnf']==json.loads(old.read('encode.stdout'))['sha256']
                assert (t['status'],t['solver_exit']) in [('UNKNOWN',0),('PROOF_NOT_VERIFIED',20)]
            core=z.read(tag+'.jsonl')
            prefix=list(map(int,tag.split('-')[1:]))
            assert len(prefix)==len(set(prefix)) and len(prefix) in (4,5)
            assert len(json.loads(core)['columns'])==10
            assert all(c[5]==1 for c in json.loads(core)['columns'])
            children=[]
            for h in sorted(set(range(10))-set(prefix)):
                child=tag+'-'+str(h)
                (out/(child+'.jsonl')).write_bytes(core)
                children.append(child)
            jobs.extend(children)
            parents[tag]=children
        assert len(set(jobs))==len(jobs)==47 and set(jobs).isdisjoint(sel['probes'])
        assert all(not b.startswith(a+'-') for a in records for b in sel['probes'])
        data=dict(head=head,prior=previous,probes=jobs,parents=parents,source=records)
        (out/'selection.json').write_text(json.dumps(data)+chr(10))
        print(Counter(t['result']['status'] for t in records.values()),len(jobs))

def collect():
    sel=json.loads(Path('inputs/selection.json').read_bytes())
    assert sel['head']==head and sel['prior']==previous
    results={}
    for tag in sel['probes']:
        p=Path('briefs')/f'deep127-brief-{tag}-{head}'
        x=json.loads((p/'result.json').read_bytes())
        assert x['tag']==tag and x['head']==head
        assert x['solver_exit']==int((p/'solve.exit.txt').read_bytes())
        assert x['physical_cnf']==json.loads((p/'encode.stdout').read_bytes())['sha256']
        assert tag not in records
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
