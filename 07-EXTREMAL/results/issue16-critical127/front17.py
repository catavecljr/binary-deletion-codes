import gzip,shutil
from hashlib import file_digest
from pathlib import Path
from zipfile import ZipFile
from hashlib import sha256
from collections import Counter
import io, json, os, subprocess, sys
here=Path(__file__).resolve().parent
out=Path('evidence')
previous='28357cbf2b25e2acf3657719011c86a4a8838f91'
head=os.environ["GITHUB_SHA"]
records=json.loads((here/'pending17.json').read_bytes())

def archive(aid,digest):
    cmd=['gh','api','repos/catavecljr/binary-deletion-codes/actions/artifacts/%d/zip'%aid]
    for _ in range(3):
        r=subprocess.run(cmd,capture_output=True)
        print(cmd,r.returncode,sha256(r.stdout).hexdigest(),flush=True)
        if r.returncode==0 and sha256(r.stdout).hexdigest()==digest:return ZipFile(io.BytesIO(r.stdout))
    raise ValueError(aid)

def plan():
    parents={}
    known={}
    for layer,pid,pdg,rid,rdg in [
        ('wave',16718874253,'774bc420c9a5fbb622ec02c39563ba9972a640201357a6c1309e4dacda1c95e7',16846748795,'132de99ce6eee49c2e7cbecf5bbc0867f100164625eb0d1dfc24a66647470eee'),
        ('deep',16823333154,'635c7727bb6645cb3a0fda719e9b9909f1ad533675c3d4d54b9bf859c37a9810',17079959687,'175c78fbdaeeb27c1303263cea2bd6739354b38b23437372484e4d28aaa2dc61')]:
        with archive(pid,pdg) as z,archive(rid,rdg) as r:
            sel=json.loads(z.read('selection.json'))
            results=json.loads(r.read('result.json'))
            assert int(z.read('plan.exit.txt'))==int(r.read('collect.exit.txt'))==0
            assert sel['head']==results['head']
            assert sorted(sel['probes'])==sorted(results['records'])
            if layer=='deep':
                assert len(sel['parents'])==9
                for t,kids in sel['parents'].items():
                    assert set(kids)=={t+'-'+str(i) for i in set(range(10))-set(map(int,t.split('-')[1:]))}
                    del known[t]
            for tag,d in results['records'].items():
                if d['status']=='UNSAT':continue
                known[tag]=d
                if tag not in records:continue
                rec=records[tag]
                assert layer==rec['origin'] and all(rec[k]==v for k,v in d.items())
                core=z.read(tag+'.jsonl')
                assert all(c[5]==1 for c in json.loads(core)['columns'])
                if d['status']=='UNKNOWN':
                    options=sorted(set(range(10))-set(map(int,tag.split('-')[1:])))
                    todo=[tag+'-'+str(i) for i in options]
                else:
                    assert d['status']=='PROOF_NOT_VERIFIED' and d['solver_exit']==20
                    todo=[tag]
                assert todo==rec['jobs']
                for child in todo:(out/(child+'.jsonl')).write_bytes(core)
                parents[tag]=todo
    assert set(known)==set(records)==set(parents)
    assert sum(v['origin']=='wave' for v in records.values())==5
    assert all(not b.startswith(a+'-') for a in records for b in records)
    replay=[a for a in parents if parents[a]==[a]]
    split=[b for a in parents for b in parents[a] if b!=a]
    assert len(replay)==10 and len(split)==47 and len(set(replay+split))==57
    data=dict(head=head,prior=previous,probes=replay+split,parents=parents,source=records)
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
        assert int(z.read("check.exit.txt"))==0
        assert b"s TIMEOUT" in z.read("check.stdout").splitlines()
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
        p=Path('briefs')/f'front17-brief-{tag}-{head}'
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
