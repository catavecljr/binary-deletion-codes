"""General occurrence-order decisions on the 24 mixed tables, their common projection and small three/four-word queries."""
from collections import Counter
from hashlib import sha256
from itertools import combinations
from pathlib import Path
from zipfile import ZipFile
import argparse
import json
import sys

HERE=Path(__file__).resolve().parent
PREV='ca757360577e93fdff111f2229e5e42b21659d6c'
RUN=47761462730
ORIGINALS={
    'next-coverage':(16034756660,'6e0408c13b65f7281725d068264e1349b076ee00949ac068463d83fbedc86c75'),
    'next-proof-0':(16034033945,'fe209e0d56a26651a1f17ac7dd7451f5ccdc1fc4935b58c18c850e7d21b15520'),
}
COMMON='4411 4411 4411 1144 4131 1341 2034 3024 2034 3044 4402 4403 4403 1404'
THREE=('233 333 434 444','333 333 333 444','333 333 344 434',
       '133 434 434 444','234 434 434 434','224 443 443 444','234 344 433 444','333 344 344 344')
ARITIES={'common':4,'short-four':4,'short-three':3,'full':4}

def compact(path,obj):path.write_text(json.dumps(obj,separators=(',',':'))+'\n',encoding='ascii')

def setup(results):
    rem=results/'issue16-four-remaining'
    sys.path[:0]=[str(rem),str(rem/'h6-next'),str(results/'issue16-four-coupled')]

def plan(results,ci,out):
    from match import Target,columns,check_injection
    from sources import collect
    folder=ci/PREV;folder.mkdir(parents=True,exist_ok=True)
    for name,(item,digest) in ORIGINALS.items():collect(name+'-'+PREV,dict(id=item,sha256=digest),folder,PREV,RUN)
    with ZipFile(folder/('next-coverage-'+PREV+'.zip')) as z:
        assert int(z.read('combine.exit.txt'))==0
        tables={str(q):z.read('open-'+str(q)+'.txt').decode().splitlines() for q in (12,14)}
        sizes=json.loads(z.read('coverage.json'))['covered']
        assert all(len(ps)==len(set(ps))==sizes[q]['open'] for q,ps in tables.items()) and [len(tables[q]) for q in ('12','14')]==[341,211]
    src=results/'issue16-four-remaining/h6-double/spectra.jsonl'
    assert sha256(src.read_bytes().replace(b'\r\n',b'\n')).hexdigest()=='6dd68c48834c699e27ce97334fea8c0868ace2eaf4ad0f03044a75c17408ac27'
    full=[r for ln in src.read_text().splitlines() if (r:=json.loads(ln))['type']=='1134+1244']
    assert Counter(r['ordinal'] for r in full)=={1635:6,1817:16,1957:2}
    tables['25']=[r['profile'] for r in full]
    stored=json.loads((HERE/'common-injections.json').read_text())
    assert stored['profile']==COMMON and [r['profile'] for r in stored['sources']]==tables['25']
    for r in stored['sources']:
        big=columns(r['profile']);sm=columns(COMMON);assert len(big)==25 and tuple(map(sum,zip(*big)))==(65,)*4
        check_injection(sm,big,r['rows'],r['columns']);assert Target(big).embedding(sm)
    seven=(HERE/'four-queries.txt').read_text().splitlines();assert len(seven)==len(set(seven))==7
    jobs=[('common',COMMON)]+[('short-four',s) for s in seven]+[('short-three',s) for s in THREE]+[('full',s) for s in tables['25']]
    assert len(jobs)==len(set(p for name,p in jobs))==40
    for name,s in jobs:assert all(len(c)==ARITIES[name] and 0<=min(c)<=max(c)<=4 for c in columns(s))
    compact(out,dict(tables=tables,jobs=[dict(kind=k,profile=p) for k,p in jobs],base=PREV,run=RUN))
    print(json.dumps(dict(cases=len(jobs),types=dict(Counter(k for k,p in jobs)),tables={q:len(v) for q,v in tables.items()})))

def check_words(p,words,expected):
    from cross_witnesses import lcs,bit_lcs
    from match import columns
    cols=columns(p);rows=[list(map(lambda x:ord(x)-48,w)) if isinstance(w,str) else w for w in words]
    assert len(rows)==len(cols[0])
    for i,row in enumerate(rows):assert Counter(row)==+Counter({j:c[i] for j,c in enumerate(cols)})
    label=[f(x,y) for x,y in combinations(rows,2) for f in (lcs,bit_lcs)]
    assert label[::2]==label[1::2]==expected and max(expected)<=4
    return rows

def solve(plan_file,i,solver,out,seconds):
    from decide import quartet,triple
    jobs=json.loads(plan_file.read_text())['jobs'];j=jobs[i];p=j['profile'];case=out/'case'
    if j['kind']=='short-three':r=triple(p,'word',seconds,case,solver,Path('.'))
    else:r=quartet(p,solver,case,seconds)
    assert r['profile']==p and r['exit']==int((case/'solver.exit.txt').read_text())
    if r['status']=='SAT':
        assert r['exit']==10 and 's SATISFIABLE' in (case/'solver.stdout').read_text()
        words=check_words(p,r['words'],r['lcs'])
        if j['kind']=='full':assert len(words)==4 and all(len(w)==65 for w in words)
    elif r['status']=='UNSAT':
        assert r['exit']==20 and r['proof_exit']==int((case/'verify.exit.txt').read_text())==0
        assert 's UNSATISFIABLE' in (case/'solver.stdout').read_text() and 's VERIFIED' in (case/'verify.stdout').read_text()
        assert (case/'instance.cnf.gz').is_file() and (case/'solver.drat.gz').is_file() and r['proof']['archived']
    else:assert r['status']=='UNKNOWN'
    receipt=dict(job=i,**j,decision=r);compact(out/'judgment.json',receipt)
    print(json.dumps(dict(job=i,kind=j['kind'],status=r['status'],solver_exit=r['exit'],proof_exit=r.get('proof_exit'))))

def combine(plan_file,head,out):
    from match import Target,columns,check_injection
    data=json.loads(plan_file.read_text());records=[]
    for i,j in enumerate(data['jobs']):
        d=Path('parts')/f'mixed-decision-{i}-{head}';assert (d/'head.txt').read_text().strip()==head and int((d/'query.exit.txt').read_text())==0
        rec=json.loads((d/'judgment.json').read_text());assert rec['job']==i and all(rec[k]==v for k,v in j.items())
        r=rec['decision'];assert r['profile']==j['profile']
        if r['status']=='SAT':check_words(j['profile'],r['words'],r['lcs'])
        if r['status']=='UNSAT':assert r['exit']==20 and r['proof_exit']==0
        records.append(rec)
    figures={}
    with (out/'injections.jsonl').open('w',encoding='ascii') as trace:
        for q,tables in data['tables'].items():
            remaining=[];count=0
            for k,p in enumerate(tables):
                big=columns(p);t=Target(big);hits=[]
                for r in records:
                    if r['decision']['status']!='UNSAT':continue
                    sm=columns(r['profile']);m=t.embedding(sm)
                    if m:check_injection(sm,big,*m);hits.append(dict(job=r['job'],rows=m[0],columns=m[1]))
                if hits:trace.write(json.dumps(dict(q=int(q),index=k,profile=p,hits=hits),separators=(',',':'))+'\n');count+=1
                else:remaining.append(p)
                if q=='25' and records[len(records)-len(tables)+k]['decision']['status']=='SAT':assert not hits
            (out/f'open-{q}.txt').write_text(''.join(p+'\n' for p in remaining),encoding='ascii')
            figures[q]=dict(initial=len(tables),newly_excluded=count,open_after_negative_projections=len(remaining))
    summary=dict(head=head,original=PREV,run=RUN,coverage=figures,decisions=records)
    compact(out/'coverage.json',summary);print(json.dumps(dict(coverage=figures,statuses=dict(Counter(r['decision']['status'] for r in records)))))

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--results',type=Path,default=HERE.parent)
    sub=ap.add_subparsers(dest='mode',required=True);g=sub.add_parser('plan');g.add_argument('--ci',type=Path,default=Path('archives'));g.add_argument('--out',type=Path,default=Path('evidence/plan.json'))
    g=sub.add_parser('solve');g.add_argument('index',type=int);g.add_argument('--seconds',type=int,required=True);g.add_argument('--plan',type=Path,default=Path('prep/plan.json'));g.add_argument('--bin',type=Path,default=Path('solver/bin'));g.add_argument('--out',type=Path,default=Path('evidence'))
    g=sub.add_parser('combine');g.add_argument('head');g.add_argument('--plan',type=Path,default=Path('prep/plan.json'));g.add_argument('--out',type=Path,default=Path('evidence'))
    a=ap.parse_args();setup(a.results)
    if a.mode=='plan':plan(a.results,a.ci,a.out)
    elif a.mode=='solve':solve(a.plan,a.index,a.bin,a.out,a.seconds)
    else:combine(a.plan,a.head,a.out)

if __name__=='__main__':main()
