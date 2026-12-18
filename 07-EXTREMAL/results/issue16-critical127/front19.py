import gzip,shutil
from hashlib import file_digest
from pathlib import Path
from zipfile import ZipFile
from hashlib import sha256
from collections import Counter
import io, json, os, subprocess, sys
here=Path(__file__).resolve().parent
out=Path('evidence')
previous='6d9c0bd340de1f382482289ef672f36e799c8164'
head=os.environ["GITHUB_SHA"]
records=json.loads((here/'pending19.json').read_bytes())

def archive(aid,digest):
    cmd=['gh','api','repos/catavecljr/binary-deletion-codes/actions/artifacts/%d/zip'%aid]
    for _ in range(3):
        r=subprocess.run(cmd,capture_output=True)
        print(cmd,r.returncode,sha256(r.stdout).hexdigest(),flush=True)
        if r.returncode==0 and sha256(r.stdout).hexdigest()==digest:return ZipFile(io.BytesIO(r.stdout))
    raise ValueError(aid)

def plan():
    with archive(17104954229,'19a872fc1b4fefba3da6e84d8c3c91033670600a54eda1f05ad9ff4f91db8134') as z,archive(17221571593,'82628dc81e5433399c8bbc0614f6f477bba7806fa2c130ec557fe029a9dedf5a') as r:
        sel=json.loads(z.read('selection.json'))
        res=json.loads(r.read('result.json'))
        assert sel['head']==res['head']==previous
        assert int(z.read('plan.exit.txt'))==int(r.read('collect.exit.txt'))==0
        assert sorted(sel['probes'])==sorted(res['records']) and len(sel['probes'])==57
        assert len(sel['parents'])==20 and sorted(sum(sel['parents'].values(),[]))==sorted(sel['probes'])
        todo={t:v for t,v in res['records'].items() if v['status']!='UNSAT'}
        assert set(todo)==set(records) and len(todo)==14
        assert res['remaining']=={t:[k for k in kids if k in todo] for t,kids in sel['parents'].items()}
        assert sum(bool(k) for k in res['remaining'].values())==7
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
        assert len(replay)==1 and len(split)==51 and len(set(replay+split))==52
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
        p=Path('briefs')/f'front19-brief-{tag}-{head}'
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
