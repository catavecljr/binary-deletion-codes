"""Replay the zero-private, 1234, and five-equal-1144 branches using explicit injections."""
from argparse import ArgumentParser
from collections import Counter
from functools import lru_cache
from hashlib import sha256
from itertools import combinations,permutations
from pathlib import Path
from zipfile import ZipFile
import json

from bounds import projections,rank
from geometry import cases,families,menu
from match import Target,check_injection,columns
from private import exact,splits
from six_shapes import all_high,local,size_cases

HERE=Path(__file__).resolve().parent
PR20='1281d198d29968da6e874bc52c7ebb91dc967995'
PURE_FOUR='1144 1144 1144 1144 1144 1144 4420 4420 4430 4430 4440'
FOLLOW='35314b7d63756d511b43cad144898d3b55407ddb'


def fmt(p):return ' '.join(''.join(map(str,c)) for c in p)

def lcs(a,b):
    saved=[0]*(len(b)+1)
    for x in a:
        old=saved.copy()
        for j,y in enumerate(b,1):saved[j]=old[j-1]+1 if x==y else max(old[j],saved[j-1])
    return saved[-1]


def verified(repo,ci,pool):
    records=json.loads(pool.read_text());archives=json.loads((HERE/'archives.json').read_text())
    archive=next(r for r in archives if 'repo_path' in r)
    f=repo/archive['repo_path'];assert sha256(f.read_bytes()).hexdigest()==archive['sha256']
    members={}
    with ZipFile(f) as z:
        assert z.read('head.txt').decode().strip()==archive['head']==PR20
        for key,source in records.items():
            if 'group' in source:continue
            if 'elementary' in source:assert key=='444 444';continue
            n=source['member']
            if n not in members:members[n]=z.read(n).splitlines()
            r=json.loads(members[n][source['index']]);r=r.get('result',r)
            assert r['status']=='UNSAT' and r.get('core',r['profile'])==key
    for rec in archives:
        if 'repo_path' in rec:continue
        f=ci/rec['head']/rec['archive'];assert sha256(f.read_bytes()).hexdigest()==rec['sha256']
        with ZipFile(f) as z:
            assert z.read('head.txt').decode().strip()==rec['head']
            if rec['head']==FOLLOW:
                queries=json.loads((HERE/'queries.json').read_text());j=rec['query']
                v=json.loads(z.read('case/result.json'));p=columns(queries[j]['profile'])
                assert v['mode']=='word' and columns(v['profile'])==p and v['exit']==int(z.read('case/solver.exit.txt'))
                if j==1:
                    assert v['status']=='UNSAT' and v['exit']==20 and v['proof_exit']==int(z.read('case/verify.exit.txt'))==0
                    assert b's VERIFIED' in z.read('case/verify.stdout') and 'case/solver.drat.gz' in z.namelist()
                else:
                    assert j==0 and v['status']=='SAT' and v['exit']==10 and int(z.read('case/decode.exit.txt'))==0
                    words=[tuple(ord(c)-48 for c in w) for w in v['words']]
                    assert all(0<=x<len(p) for w in words for x in w)
                    assert tuple(zip(*(tuple(w.count(i) for i in range(len(p))) for w in words)))==p
                    assert [lcs(x,y) for x,y in combinations(words,2)]==v['lcs']==[4,4,4]
                    hw=[tuple(x for x in w if x<6) for w in words]
                    order=hw[2][::4]
                    assert tuple(x for c in order for x in [c]*4)==hw[2] and hw[1]==order[::-1]
                continue
            for key,src in records.items():
                if src.get('group')!=rec['group']:continue
                v=json.loads(z.read(src['member']));tag=src['member'].rsplit('/',1)[0]+'/'
                assert v['mode']=='word' and v['profile']==key and v['status']=='UNSAT'
                assert v['exit']==int(z.read(tag+'solver.exit.txt'))==20
                assert v['proof_exit']==int(z.read(tag+'verify.exit.txt'))==0
                assert b's VERIFIED' in z.read(tag+'verify.stdout') and tag+'solver.drat.gz' in z.namelist()
    assert len(archives)==4 and {a['query'] for a in archives if a['head']==FOLLOW}=={0,1}
    assert all('group' not in src or src['group'] in {a.get('group') for a in archives} for src in records.values())
    return sorted(records,key=lambda k:(len(k.split()),sum(int(x) for x in k if x!=' '),k))


@lru_cache(None)
def canonical(p):
    return min(tuple(sorted(tuple(c[i] for i in per) for c in p)) for per in permutations(range(len(p[0]))))


def layouts(scope,shard,stats):
    if scope=='zero':
        for v in ('0134','0224'):
            for k,high in enumerate(families(tuple(map(int,v)))):
                stats['initial_'+v]+=1
                if shard and k%shard[1]!=shard[0]:continue
                for P,H,ell,e,s in cases(high):
                    stats['sizes_'+v]+=1
                    yield v,k,high,P,H,e,ell,s,False
        return
    for k,(special,high) in enumerate(all_high()):
        typ='+'.join(sorted(''.join(map(str,sorted(c))) for c in special)) or '1144'
        if scope=='1234' and typ!='1234':continue
        if scope=='parallel' and max((high.count(c) for c in high if sorted(c)==[1,1,4,4]),default=0)<5:continue
        stats['initial_'+scope]+=1
        if shard and k%shard[1]!=shard[0]:continue
        for e,s,ell,P,H in size_cases(high):
            if s>1:continue
            stats['sizes_'+scope]+=1
            yield scope,k,high,P,H,e,ell,s,True


def remainder(scope,high,public,e,ell,s,H,k,directed,tests,trace,stats,failures,cuts):
    options=menu if directed else local
    face=[options(public[i],e[i],ell[i]) for i in range(4)]
    if not all(face):return
    if scope in ('0134','0224'):use='zero'
    elif scope=='parallel':use='parallel-'+str(int(all(sorted(c)==[1,1,4,4] for c in high)))
    else:use='1234'
    keys,known,follow=tests[use]
    @lru_cache(None)
    def blocked(p):
        if p in known:return known[p]
        target=Target(p)
        for key,small in keys:
            m=target.embedding(small)
            if m:
                check_injection(small,p,*m);known[p]=(key,m[0],m[1]);return known[p]
        known[p]=None
    @lru_cache(None)
    def private_options(i,d):
        fee=4*ell[i]-sum(map(rank,public[i]));passed=[]
        for p in exact(e[i],ell[i],fee,d):
            full=tuple(sorted(public[i]+p))
            if sum(map(rank,full))>64 or sum(sum(c)>=11 for c in full)>3:continue
            if any(sum(max(0,sum(c)-8-j) for c in full)>(4-j)**2 for j in range(4)):continue
            p3=canonical(full)
            p4=canonical(tuple(sorted(high+tuple(c[:i]+(0,)+c[i:] for c in p)))) if follow else ()
            passed.append((p3,p4))
        return tuple(sorted(set(passed)))
    for edge in combinations(range(4),2) if s else [()]:
        target=tuple(4*(25-len(high)-e[i]-s+int(i in edge))+H[i]-65 for i in range(4))
        if min(target)<0:continue
        groups=[{d[:i]+(0,)+d[i:]:d for d in face[i] if all(x<=t for x,t in zip(d,target[:i]+target[i+1:]))} for i in range(4)]
        records=list(splits(groups,target))
        if not records:continue
        stats['layouts_'+scope]+=1;stats['deficits_'+scope]+=len(records)
        if scope=='parallel':
            stats['layouts_'+use]+=1;stats['deficits_'+use]+=len(records)
        priority=sorted(range(4),key=lambda i:len(groups[i]))
        cut=[]
        for ix,ds in enumerate(records):
            for i in priority:
                ps=private_options(i,groups[i][ds[i]])
                evidence=[]
                for p,big in ps:
                    if follow and (m:=Target(big).embedding(follow)):
                        check_injection(follow,big,*m);evidence.append((big,(PURE_FOUR,m[0],m[1])));continue
                    witness=blocked(p)
                    if not witness:break
                    evidence.append((p,witness))
                else:
                    for p,witness in evidence:trace[use,p]=witness
                    cut.append((i,tuple(sorted({(use,p) for p,w in evidence}))))
                    break
            else:
                failures.append(dict(scope=scope,ordinal=k,e=e,ell=ell,edge=edge,deficits=ds,faces=[len(private_options(i,groups[i][ds[i]])) for i in range(4)]))
                cut.append((-1,()))
        cuts.append((dict(scope=scope,ordinal=k,high=fmt(high),e=e,ell=ell,edge=edge,target=target),cut))


def main():
    cli=ArgumentParser(description=__doc__);cli.add_argument('--repo',type=Path,required=True);cli.add_argument('--ci',type=Path,required=True)
    cli.add_argument('--kind',choices=['zero','1234','parallel','all'],default='all');cli.add_argument('--shard',nargs=2,type=int)
    cli.add_argument('--pool',type=Path,default=HERE/'kernels.json');cli.add_argument('--trace',type=Path);cli.add_argument('--cuts',type=Path);cli.add_argument('--check-trace',type=Path);cli.add_argument('--failures',type=Path);cli.add_argument('--no-queries',action='store_true');args=cli.parse_args()
    keys=verified(args.repo,args.ci,args.pool);actual=[(q,columns(q)) for q in keys]
    queries=[q['profile'] for q in json.loads((HERE/'queries.json').read_text())];tests={}
    for use in ('zero','1234','parallel-0','parallel-1'):
        check=list(actual)
        if use=='zero':check=[x for x in check if x[0] in {'244 424 444','144 344 434 443','434 344 344 414 414'}]
        follow=None
        if use=='parallel-0' and not args.no_queries:
            q=queries[1];check.insert(0,(q,columns(q)))
        if use=='parallel-1' and not args.no_queries:follow=columns(PURE_FOUR)
        tests[use]=(check,{},follow)
    assert json.loads((HERE/'next-query.json').read_text())['profile']==PURE_FOUR
    stats=Counter();trace={};fail=[];cuts=[]
    for scope in ('zero','1234','parallel') if args.kind=='all' else (args.kind,):
        for use,k,high,P,H,e,ell,s,directed in layouts(scope,args.shard,stats):
            remainder(use,high,P,e,ell,s,H,k,directed,tests,trace,stats,fail,cuts)
    witnesses=[dict(use=use,profile=fmt(p),core=q,rows=x,columns=y) for (use,p),(q,x,y) in sorted(trace.items())]
    serial=''.join(json.dumps(r,separators=(',',':'))+'\n' for r in witnesses)
    ids={key:i for i,key in enumerate(sorted(trace))}
    cut_rows=[]
    for row,cover in cuts:
        groups=[];index={};choice=[]
        for face,ks in cover:
            key=(face,tuple(ids[k] for k in ks))
            if key not in index:index[key]=len(groups);groups.append(key)
            choice.append(index[key])
        row.update(groups=groups,cuts=choice);cut_rows.append(row)
    cut_serial=''.join(json.dumps(r,separators=(',',':'))+'\n' for r in cut_rows)
    if args.trace:args.trace.write_text(serial,encoding='ascii')
    if args.cuts:args.cuts.write_text(cut_serial,encoding='ascii')
    if args.check_trace:
        assert args.kind=='all' and not args.shard and not args.no_queries
        expected=args.check_trace.read_text(encoding='ascii');assert serial==expected
        assert args.check_trace.with_name('cuts.jsonl').read_text(encoding='ascii')==cut_serial
        assert len(cut_rows)==57 and sum(len(r['cuts']) for r in cut_rows)==2271
        assert [(stats['initial_'+s],stats['sizes_'+s],stats['layouts_'+s],stats['deficits_'+s]) for s in ('0134','0224','1234','parallel')]==[(462,10,1,169),(246,2,1,180),(252,25,3,130),(33,60,52,1792)]
        for ln in expected.splitlines():
            r=json.loads(ln);check_injection(columns(r['core']),columns(r['profile']),r['rows'],r['columns'])
    if args.failures:args.failures.write_text(''.join(json.dumps(r,separators=(',',':'))+'\n' for r in fail),encoding='ascii')
    print(json.dumps(dict(stats=stats,uncovered_deficits=len(fail),trace=len(witnesses),actual_cores=len({r['core'] for r in witnesses if r['core']!=PURE_FOUR}),pure_four_mandatory=any(r['core']==PURE_FOUR for r in witnesses),raised_unsat_used=any(r['core']==queries[1] for r in witnesses))))
    if fail:raise SystemExit(2)


if __name__=='__main__':main()
