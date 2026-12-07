"""Plan and report the two single-exceptional q=25 families and the new small-alphabet probes."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile
import argparse
import json
import sys

HERE=Path(__file__).resolve().parent
MIXED='265bd9622b3e387a2eb102350810d294826990e1'
BASE_RUN=47764820399

def setup(results):
    rem=results/'issue16-four-remaining';sys.path[:0]=[str(rem/'h6-next'),str(rem),str(results/'issue16-mixed-orders'),str(results/'issue16-four-coupled')]

def prepare(repo,ci,out):
    from sources import collect
    from match import Target,columns,check_injection
    previous=json.loads((HERE/'mixed-artifacts.json').read_text());assert previous['head']==MIXED and previous['run']==BASE_RUN
    def fetch(head,run,name,aid,sha):
        folder=ci/head;folder.mkdir(parents=True,exist_ok=True);key=name+'-'+head
        collect(key,dict(id=aid,sha256=sha),folder,head,run);return folder/(key+'.zip')
    fetch('ca757360577e93fdff111f2229e5e42b21659d6c',47761462730,'next-proof-0',16034033945,'fe209e0d56a26651a1f17ac7dd7451f5ccdc1fc4935b58c18c850e7d21b15520')
    source=json.loads((HERE/'historical.json').read_text());records={}
    for e in source:
        f=fetch(e['head'],e['run'],e['name'],e['id'],e['sha256'])
        with ZipFile(f) as z:
            for name,q in e['members'].items():
                r=json.loads(z.read(name));tag=name.rsplit('/',1)[0]+'/'
                assert r['profile']==q and r['status']=='UNSAT' and r['exit']==int(z.read(tag+'solver.exit.txt'))==20
                assert r['proof_exit']==int(z.read(tag+'verify.exit.txt'))==0 and b's VERIFIED' in z.read(tag+'verify.stdout')
                records[name]=r
    meta={r['name']:r for r in previous['artifacts']};req=('mixed-coverage','mixed-proof-11')
    paths={key:fetch(MIXED,BASE_RUN,key,meta[key]['id'],meta[key]['sha256']) for key in req}
    with ZipFile(paths['mixed-coverage']) as z:
        assert int(z.read('combine.exit.txt'))==0;old=json.loads(z.read('coverage.json'))
        assert old['head']==MIXED and len(old['decisions'])==40
        small={q:z.read('open-'+q+'.txt').decode().splitlines() for q in ('12','14')}
    with ZipFile(paths['mixed-proof-11']) as z:
        r=json.loads(z.read('case/result.json'));assert r==old['decisions'][11]['decision'] and r['profile']=='133 434 434 444'
        assert r['status']=='UNSAT' and r['exit']==int(z.read('case/solver.exit.txt'))==20
        assert r['proof_exit']==int(z.read('case/verify.exit.txt'))==0 and b's VERIFIED' in z.read('case/verify.stdout')
    previous_core=columns(records['case-63/decision.json']['profile'])
    def cut(tables,q):
        keep=[];hits=[]
        for i,p in enumerate(tables):
            target=columns(p);m=Target(target).embedding(q)
            if m:check_injection(q,target,*m);hits.append(dict(index=i,profile=p,rows=m[0],columns=m[1]))
            else:keep.append(p)
        return keep,hits
    cuts={};tables={}
    for q in ('12','14'):tables[q],cuts[q]=cut(small[q],previous_core)
    assert [len(small[q]) for q in ('12','14')]==[94,63] and [len(tables[q]) for q in ('12','14')]==[93,63]
    reference=[json.loads(l) for l in (HERE/'original-tables.jsonl').read_text().splitlines()]
    assert Counter(r['kind'] for r in reference)=={'1134':10,'1344':48}
    tables['25']=[];family=[]
    for k in ('1134','1344'):
        full=[r['profile'] for r in reference if r['kind']==k];kept,cuts[k]=cut(full,columns('133 434 434 444'))
        assert len(kept)=={'1134':8,'1344':48}[k]
        for p in full:
            t=columns(p);assert len(t)==25 and tuple(map(sum,zip(*t)))==(65,)*4
            assert sorted(''.join(map(str,sorted(c))) for c in t if min(c)>0)==sorted(['1144']*5+[k])
        tables['25'].extend(kept);family.extend([k]*len(kept))
    probes=json.loads((HERE/'small-probes.json').read_text())
    shared=(HERE/'shared-three.txt').read_text().splitlines()
    maps=[]
    for q in shared:
        sm=columns(q);hits=[]
        for i,p in enumerate(tables['25']):
            t=columns(p);m=Target(t).embedding(sm)
            if m:check_injection(sm,t,*m);hits.append(dict(index=i,rows=m[0],columns=m[1]))
        maps.append(hits)
    assert [sum(family[h['index']]=='1344' for h in a) for a in maps]==[42,3,2,1]
    assert {h['index'] for a in maps for h in a if family[h['index']]=='1344'}=={i for i,f in enumerate(family) if f=='1344'}
    jobs=[dict(kind=arity,group=grp,profile=q) for grp,arity,vals in [('shared-1344','short-three',shared),('small-established','short-three',probes['certified_candidates']),('small-established-four','short-four',probes['certified_quartets']),('small-exploratory','short-three',probes['exploratory'])] for q in vals]
    jobs.extend(dict(kind='full',group=k,profile=p) for k,p in zip(family,tables['25']))
    assert len(jobs)==len(set(j['profile'] for j in jobs))==72
    out.write_text(json.dumps(dict(tables=tables,jobs=jobs,cuts=cuts,shared_maps=maps,families=family,previous=MIXED,previous_run=BASE_RUN),separators=(',',':'))+'\n')
    print(json.dumps(dict(size={k:len(v) for k,v in tables.items()},jobs=dict(Counter(r['group'] for r in jobs)),cuts={k:len(v) for k,v in cuts.items()})))

def combine(plan_path,head,out):
    from batch import combine as prior_combine
    prior_combine(plan_path,head,out)
    doc=json.loads((out/'coverage.json').read_text());p=json.loads(plan_path.read_text())
    doc['original']=MIXED;doc['run']=BASE_RUN
    dc=doc['decisions'];kinds=Counter((r['group'],r['decision']['status']) for r in dc)
    covered={i['index'] for l in (out/'injections.jsonl').read_text().splitlines() if (i:=json.loads(l))['q']==25}
    doc['families']={k:dict(start=p['families'].count(k),excluded=sum(p['families'][i]==k for i in covered)) for k in set(p['families'])}
    doc['statuses']={k:{status:n for (group,status),n in kinds.items() if group==k} for k in sorted({group for group,status in kinds})}
    (out/'coverage.json').write_text(json.dumps(doc,separators=(',',':'))+'\n');print(json.dumps(dict(families=doc['families'],statuses=doc['statuses'])))

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--repo',type=Path,default=Path('.'));ap.add_argument('--ci',type=Path,default=Path('archives'))
    ap.add_argument('--prior-module',type=Path);sub=ap.add_subparsers(dest='mode',required=True)
    cc=sub.add_parser('plan');cc.add_argument('--out',type=Path,default=Path('evidence/plan.json'))
    sub.add_parser('combine').add_argument('head')
    a=ap.parse_args();setup(a.repo.resolve()/'07-EXTREMAL/results')
    if a.prior_module:sys.path.insert(0,str(a.prior_module))
    if a.mode=='plan':prepare(a.repo,a.ci,a.out)
    else:combine(Path('prep/plan.json'),a.head,Path('evidence'))

if __name__=='__main__':main()
