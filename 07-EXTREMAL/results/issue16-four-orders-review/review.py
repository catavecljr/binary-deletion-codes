"""Reconstruct both source plans, independently replay all 112 original decisions and audit the published projection coverage."""
from argparse import ArgumentParser
from collections import Counter
from functools import lru_cache
from hashlib import file_digest
from itertools import combinations
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import gzip
import json
import shutil
import sys

HERE=Path(__file__).resolve().parent
RUNS=json.loads((HERE/'artifacts.json').read_text())
STAGES=('mixed','single')
SIZES=(40,72)
def save(path,v):path.write_text(json.dumps(v,separators=(',',':'))+'\n',encoding='ascii')
def setup(repo):
    rr=repo.resolve()/'07-EXTREMAL/results'
    sys.path[:0]=[str(rr/'issue16-four-remaining/h6-next'),str(rr/'issue16-mixed-orders'),str(rr/'issue16-four-remaining'),str(rr/'issue16-four-small'),str(rr/'issue16-three'),str(rr/'issue16-four-coupled')]
    return rr
def fetch(stage,key,cache):
    from sources import collect
    spec=RUNS[stage];head=spec['head'];r=spec['artifacts'][key];archive=key+'-'+head
    target=cache/head;target.mkdir(parents=True,exist_ok=True)
    collect(archive,r,target,head,spec['run']);return target/(archive+'.zip')
def validated_file(path,member):
    with ZipFile(path) as z:return json.loads(z.read(member))
def ordered(plan):return [(st,i,x) for st in STAGES for i,x in enumerate(plan[st]['jobs'])]

def source(repo,cache,out):
    import batch
    from importlib.util import spec_from_file_location,module_from_spec
    rr=setup(repo);sn=rr/'issue16-single-orders'
    mod=spec_from_file_location('single_source_inputs',sn/'round.py');single=module_from_spec(mod);mod.loader.exec_module(single)
    combined={};summaries={};history=out/'history'
    cached=[(RUNS[s]['head'],k) for s in STAGES for k in ('mixed-plan','mixed-coverage')]
    cached.extend([(RUNS['mixed']['head'],'mixed-proof-11'),('ca757360577e93fdff111f2229e5e42b21659d6c','next-proof-0'),('ca757360577e93fdff111f2229e5e42b21659d6c','next-coverage')])
    cached.extend((r['head'],r['name']) for r in json.loads((sn/'historical.json').read_text()))
    for h,n in cached:
        f=cache/h/(n+'-'+h+'.zip');dest=history/h/f.name
        if f.exists() and not dest.exists():dest.parent.mkdir(exist_ok=True,parents=True);shutil.copyfile(f,dest)
    for stage in STAGES:
        plans=fetch(stage,'mixed-plan',history);actual=validated_file(plans,'plan.json')
        coverage=fetch(stage,'mixed-coverage',history);report=validated_file(coverage,'coverage.json')
        with ZipFile(plans) as z:assert int(z.read('plan.exit.txt'))==0
        with ZipFile(coverage) as z:
            assert int(z.read('combine.exit.txt'))==0
            for q in ('12','14','25'):(out/(stage+'-open-'+q+'.txt')).write_bytes(z.read('open-'+q+'.txt'))
            (out/(stage+'-injections.jsonl')).write_bytes(z.read('injections.jsonl'))
        assert report['head']==RUNS[stage]['head'] and len(report['decisions'])==SIZES[STAGES.index(stage)]
        generated=out/(stage+'-plan.json')
        if stage=='mixed':batch.plan(rr,history,generated)
        else:single.prepare(repo,history,generated)
        assert json.loads(generated.read_text())==actual
        combined[stage]=actual;summaries[stage]=report
    save(out/'plans.json',combined);save(out/'summaries.json',summaries)
    print(json.dumps({k:{'jobs':len(v['jobs']),'tables':{q:len(rows) for q,rows in v['tables'].items()}} for k,v in combined.items()}))

def dig(path):
    with path.open('rb') as f:return file_digest(f,'sha256').hexdigest()
def unpack(z,name,target):
    with z.open(name) as raw,gzip.GzipFile(fileobj=raw) as src,target.open('wb') as dest:shutil.copyfileobj(src,dest)
def digest_in_zip(z,member):
    with z.open(member) as f,gzip.GzipFile(fileobj=f) as f:return file_digest(f,'sha256').hexdigest()

def replay(repo,cache,prep,out,part,parts,tools,store_original):
    from batch import check_words
    from experiment import execute
    from four_orders import write,split_columns
    from formula import write as triple
    plan=json.loads((prep/'plans.json').read_text());reports=json.loads((prep/'summaries.json').read_text())
    assert 0<=part<parts
    rows=[]
    for serial,(stage,i,j) in enumerate(ordered(plan)):
        if serial%parts!=part:continue
        info=RUNS[stage];head=info['head'];key='mixed-proof-'+str(i);meta=info['artifacts'][key];archive=fetch(stage,key,cache)
        rec=reports[stage]['decisions'][i];assert rec['job']==i and all(rec[k]==v for k,v in j.items())
        expected=rec['decision'];profile=j['profile'];log=out/f'{stage}-{i}';log.mkdir()
        with ZipFile(archive) as z,TemporaryDirectory() as tmp:
            assert z.read('head.txt').decode().strip()==head and int(z.read('query.exit.txt'))==0
            assert json.loads(z.read('judgment.json'))==rec
            name='case/result.json' if j['kind']=='short-three' else 'case/decision.json'
            assert json.loads(z.read(name))==expected
            rc=int(z.read('case/solver.exit.txt'));assert rc==expected['exit']
            tmp=Path(tmp);cnf=tmp/'instance.cnf';proof=tmp/'source.drat'
            if j['kind']=='short-three':triple(profile,'word',tmp,cnf)
            else:write(tuple(c for c in split_columns(profile) if sum(k>0 for k in c)>=3),cnf)
            digest=dig(cnf)
            assert digest==digest_in_zip(z,'case/instance.cnf.gz')==(expected['sha256'] if j['kind']=='short-three' else expected['instance']['sha256'])
            r=dict(serial=serial,stage=stage,index=i,source_head=head,source_run=info['run'],artifact=meta['id'],archive_sha256=meta['sha256'],profile=profile,kind=j['kind'],group=j.get('group'),status=expected['status'],solver_exit=rc,instance_sha256=digest)
            if expected['status']=='UNSAT':
                assert rc==20 and b's UNSATISFIABLE' in z.read('case/solver.stdout') and b's VERIFIED' in z.read('case/verify.stdout')
                assert expected['proof_exit']==int(z.read('case/verify.exit.txt'))==0 and expected['proof']['archived']
                unpack(z,'case/solver.drat.gz',proof);proofhash=dig(proof);assert proofhash==expected['proof']['sha256']
                verified=execute(log/'drat',[str((tools/'drat-trim').resolve()),str(cnf),str(proof),'-t','600'],620)
                assert verified==0 and b's VERIFIED' in (log/'drat.stdout').read_bytes()
                r.update(proof_sha256=proofhash,original_proof_exit=0,replay_proof_exit=verified)
            else:
                assert rc==10 and expected['status']=='SAT' and b's SATISFIABLE' in z.read('case/solver.stdout')
                words=check_words(profile,expected['words'],expected['lcs']);r.update(words=words,lcs=expected['lcs'])
            save(log/'verified.json',r);rows.append(r)
        if store_original:
            dest=out/'originals'/head;dest.mkdir(parents=True,exist_ok=True);shutil.copyfile(archive,dest/archive.name)
    save(out/'replayed.json',rows);print(json.dumps([(r['serial'],r['solver_exit'],r.get('replay_proof_exit')) for r in rows]))

def combine(prep,parts,origins,out,head):
    from match import Target,columns,check_injection
    plan=json.loads((prep/'plans.json').read_text());reports=json.loads((prep/'summaries.json').read_text())
    records=[]
    for f in sorted(parts.glob('*/replayed.json')):
        assert (f.parent/'head.txt').read_text().strip()==head and int((f.parent/'replay.exit.txt').read_text())==0
        records.extend(json.loads(f.read_text()))
    assert sorted(r['serial'] for r in records)==list(range(112))
    origin={}
    for name in ('mixed','pure','1134','1344'):
        d=origins/('orders-origin-'+name+'-'+head)
        assert (d/'head.txt').read_text().strip()==head and int((d/'origin.exit.txt').read_text())==0
        origin[name]=json.loads((d/'origin.stdout').read_text())
    assert origin['mixed']['full']=={'1134+1134':21,'1134+1244':24}
    assert origin['pure']['spectra']==origin['pure']['covered']==48 and origin['1134']['complete']==10 and origin['1344']['complete']==48
    regions={};summary={};allproof=Counter()
    for stage in STAGES:
        actual=sorted((r for r in records if r['stage']==stage),key=lambda r:r['index'])
        assert len(actual)==SIZES[STAGES.index(stage)]
        statuses=Counter();certs=[]
        for r,j in zip(actual,plan[stage]['jobs']):
            assert r['profile']==j['profile'] and r['kind']==j['kind']
            if r['status']=='UNSAT':
                assert r['solver_exit']==20 and r['original_proof_exit']==r['replay_proof_exit']==0
                certs.append((r['index'],columns(r['profile'])))
            else:assert r['solver_exit']==10 and r['status']=='SAT' and max(r['lcs'])<=4
            statuses[r['status']]+=1;allproof[r['status']]+=1
        orig_maps=[json.loads(l) for l in (prep/(stage+'-injections.jsonl')).read_text().splitlines()]
        figure={}
        for q,tables in plan[stage]['tables'].items():
            kept=[];maps=[]
            for i,p in enumerate(tables):
                target=Target(columns(p));seen=[]
                for k,small in certs:
                    m=target.embedding(small)
                    if m:check_injection(small,target.big,*m);seen.append(dict(job=k,rows=list(m[0]),columns=list(m[1])))
                if not seen:kept.append(p)
                else:maps.append(dict(q=int(q),index=i,profile=p,hits=seen))
            assert maps==[r for r in orig_maps if r['q']==int(q)] and kept==(prep/(stage+'-open-'+q+'.txt')).read_text().splitlines()
            figure[q]=dict(initial=len(tables),newly_excluded=len(maps),open_after_negative_projections=len(kept))
        assert figure==reports[stage]['coverage'];regions[stage]=figure;summary[stage]=dict(statuses)
    assert allproof=={'SAT':8,'UNSAT':104}
    assert [[regions['mixed'][q]['open_after_negative_projections'],regions['single'][q]['initial'],regions['single'][q]['open_after_negative_projections']] for q in ('12','14')]==[[94,93,63],[63,63,51]]
    for stage,n in [('mixed',24),('single',56)]:
        full=[r for r in records if r['stage']==stage and r['kind']=='full']
        assert len(full)==n and all(r['status']=='UNSAT' for r in full)
    result=dict(head=head,decisions=summary,total=dict(allproof),coverage=regions,origins=origin,source_runs={s:a['run'] for s,a in RUNS.items()})
    save(out/'orders-review-results.json',result);save(out/'checked-decisions.json',sorted(records,key=lambda r:r['serial']))
    print(json.dumps(result,separators=(',',':')))

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--repo',type=Path,default=Path('.'));ap.add_argument('--cache',type=Path,default=Path('archives'));ap.add_argument('--out',type=Path,default=Path('evidence'));ap.add_argument('--prep',type=Path,default=Path('prep'))
    sp=ap.add_subparsers(dest='command',required=True);sp.add_parser('source');q=sp.add_parser('replay');q.add_argument('part',type=int);q.add_argument('--parts',type=int,default=16);q.add_argument('--bin',type=Path,default=Path('solver/bin'));q.add_argument('--originals',action='store_true')
    q=sp.add_parser('combine');q.add_argument('head');q.add_argument('--parts',type=Path,default=Path('parts'));q.add_argument('--origins',type=Path,default=Path('origins'))
    a=ap.parse_args();setup(a.repo)
    if a.command=='source':source(a.repo,a.cache,a.out)
    elif a.command=='replay':replay(a.repo,a.cache,a.prep,a.out,a.part,a.parts,a.bin,a.originals)
    else:combine(a.prep,a.parts,a.origins,a.out,a.head)

if __name__=='__main__':main()
