import gzip,shutil
from hashlib import file_digest
from pathlib import Path
from zipfile import ZipFile
from hashlib import sha256
from collections import Counter
import io, json, os, subprocess, sys
here=Path(__file__).resolve().parent
out=Path('evidence')
previous='921b45cfdc960f52acc985b2208b3476d046ab7c'
head=os.environ["GITHUB_SHA"]
records=json.loads((here/'pending20.json').read_bytes())

def archive(aid,digest):
    cmd=['gh','api','repos/catavecljr/binary-deletion-codes/actions/artifacts/%d/zip'%aid]
    for _ in range(3):
        r=subprocess.run(cmd,capture_output=True)
        print(cmd,r.returncode,sha256(r.stdout).hexdigest(),flush=True)
        if r.returncode==0 and sha256(r.stdout).hexdigest()==digest:return ZipFile(io.BytesIO(r.stdout))
    raise ValueError(aid)

def plan():
    with archive(17248263712,'edef5043ed213d17683635a5de714d43c1b61dfa01862338081e13682e95311e') as z,archive(17309036935,'5d1b569cba3820f5f899748d0dc287deecfda49a774a899e9447ef7749575423') as r:
        sel=json.loads(z.read('selection.json'))
        res=json.loads(r.read('result.json'))
        assert sel['head']==res['head']==previous
        assert int(z.read('plan.exit.txt'))==int(r.read('collect.exit.txt'))==0
        assert sorted(sel['probes'])==sorted(res['records']) and len(sel['probes'])==52
        assert len(sel['parents'])==14 and sorted(sum(sel['parents'].values(),[]))==sorted(sel['probes'])
        todo={t:v for t,v in res['records'].items() if v['status']!='UNSAT'}
        assert set(todo)==set(records) and len(todo)==21
        assert res['remaining']=={t:[k for k in kids if k in todo] for t,kids in sel['parents'].items()}
        assert sum(bool(k) for k in res['remaining'].values())==12
        assert all(not b.startswith(a+'-') for a in todo for b in todo)
        replay=[];split=[];parents={}
        for t,v in todo.items():
            core=z.read(t+'.jsonl')
            assert all(c[5]==1 for c in json.loads(core)['columns'])
            assert all(records[t][k]==x for k,x in v.items())
            if v['status']=='PROOF_NOT_VERIFIED':
                assert v['solver_exit']==20
                kids=[t];replay+=kids
            else:
                assert v['status']=='UNKNOWN' and v['solver_exit'] in (0,124)
                kids=[t+'-'+str(i) for i in sorted(set(range(10))-set(map(int,t.split('-')[1:])))]
                split+=kids
            assert kids==records[t]['jobs']
            parents[t]=kids
            for child in kids:(out/(child+'.jsonl')).write_bytes(core)
        assert not replay and len(split)==len(set(split))==62
        from math import factorial
        assert sum(factorial(11-len(t.split("-"))) for t in split)==122
        data=dict(head=head,prior=previous,parents=parents,probes=replay+split,source=records)
        (out/'selection.json').write_text(json.dumps(data)+chr(10))
        print(len(replay),len(split))


def unpack(tag):
    rec=records[tag]
    path=Path('original.zip')
    with path.open('rb') as f:assert file_digest(f,'sha256').hexdigest()==rec['digest']
    with ZipFile(path) as z:
        assert z.read('head.txt').decode().strip()==rec["head"]
        assert z.read('tag.txt').decode().strip()==tag
        assert z.read('core.jsonl')==(out/'core.jsonl').read_bytes()
        result=json.loads(z.read('result.json'))
        assert all(rec[k]==v for k,v in result.items())
        assert int(z.read('solve.exit.txt'))==20 and result['status']=='PROOF_NOT_VERIFIED'
        assert json.loads(z.read('encode.stdout'))['sha256']==rec['physical_cnf']
        print("previous checker exit",int(z.read("check.exit.txt")))
        assert b"s VERIFIED" not in z.read("check.stdout").splitlines()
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
        p=Path('briefs')/f'front20-brief-{tag}-{head}'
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
