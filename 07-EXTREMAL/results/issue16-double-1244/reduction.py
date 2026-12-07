"""Recover every double-1244 high graph and all compatible low-support spectra."""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
from itertools import combinations, product
from pathlib import Path
from zipfile import ZipFile
import argparse
import json
import os
import sys

HERE=Path(__file__).resolve().parent


def configure(results):
    for path in ('issue16-four-remaining/h6-next','issue16-four-remaining/h6-double',
                 'issue16-four-remaining','issue16-four-coupled','issue16-small-triples','issue16-mixed-orders'):
        sys.path.insert(0,str(results/path))


def save(path, obj):
    path.write_text(json.dumps(obj,separators=(',',':'))+'\n',encoding='ascii')


def lines(path, objects):
    with path.open('w',encoding='ascii') as stream:
        for record in objects:
            stream.write(json.dumps(record,separators=(',',':'))+'\n')


def source(repo,cache,out):
    from double import canonical,fmt
    from match import Target,columns,check_injection
    from remaining_mod4 import EDGES,table
    from short_profiles import prior_receipts
    from six_shapes import all_high
    from sources import collect
    manifests=json.loads((HERE/'sources.json').read_text())
    def fetch(r):
        store=cache/r['head'];store.mkdir(parents=True,exist_ok=True)
        collect(r['name'],r,store,r['head'],r['run'])
    with ThreadPoolExecutor(max_workers=5) as pool:
        list(pool.map(fetch,manifests))
    accepted={}
    def insert(profile,pin):
        p=canonical(tuple(sorted(columns(profile))))
        accepted.setdefault(p,dict(profile=fmt(p),original=profile,source=pin))
    old,_=prior_receipts()
    for p,(member,i) in old.items():
        insert(fmt(p),dict(kind='repository-pr18' if member.startswith('pr18:') else 'repository-pr20',member=member,index=i))
    for m in manifests:
        with ZipFile(cache/m['head']/(m['name']+'.zip')) as z:
            if m['name'].startswith('small-classified-'):
                for raw in z.read('coverage.jsonl').splitlines():
                    r=json.loads(raw);d=r['certificate']
                    assert r['status']==d['status']=='UNSAT' and (d['mode'],d['exit'],d['proof_exit'])==('word',20,0) and r['core']==d['profile']
                    insert(r['core'],dict(id=m['id'],member='coverage.jsonl',index=r['index']))
            elif m['name'].startswith('orders-review-summary-'):
                assert int(z.read('combine.exit.txt'))==0
                rows=json.loads(z.read('checked-decisions.json'))
                assert len(rows)==112
                for r in rows:
                    if r['status']=='UNSAT' and r['kind']!='full':
                        assert (r['solver_exit'],r['original_proof_exit'],r['replay_proof_exit'])==(20,0,0)
                        insert(r['profile'],dict(id=m['id'],member='checked-decisions.json',index=r['serial'],raw_asset=r['artifact'],raw_sha256=r['archive_sha256']))
            else:
                for member in z.namelist():
                    if not member.endswith(('/result.json','/decision.json')):continue
                    r=json.loads(z.read(member));prefix=member.rsplit('/',1)[0]+'/'
                    if r.get('status')!='UNSAT' or 'profile' not in r:continue
                    if 'mode' in r and r['mode']!='word':continue
                    assert r['exit']==int(z.read(prefix+'solver.exit.txt'))==20
                    assert r['proof_exit']==int(z.read(prefix+'verify.exit.txt'))==0
                    assert b's VERIFIED' in z.read(prefix+'verify.stdout') and prefix+'solver.drat.gz' in z.namelist()
                    insert(r['profile'],dict(id=m['id'],member=member))
    kept=[];dominated=[]
    for p in sorted(accepted,key=lambda p:(len(p[0]),len(p),sum(map(sum,p)),p)):
        target=Target(p)
        for j,v in enumerate(kept):
            q=columns(v['profile']);hit=target.embedding(q)
            if hit:
                check_injection(q,p,*hit)
                dominated.append(dict(profile=fmt(p),core=j,rows=hit[0],letters=hit[1]))
                break
        else:kept.append(accepted[p])
    _,_,modern=table(2)
    def letters(special,ordinaries):
        h=[tuple(4 if i in EDGES[e] else 1 for i in range(4)) for e in ordinaries]
        h += [tuple(4 if i in EDGES[e] else 2 if i==mark else 1 for i in range(4)) for e,mark in special]
        return canonical(tuple(sorted(h)))
    wanted={letters(*k):len(set(EDGES[k[0][0][0]])&set(EDGES[k[0][1][0]])) for k in modern}
    assert len(wanted)==19
    graphs=[]
    for k,(exc,high) in enumerate(all_high()):
        if len(exc)!=2 or any(sorted(c)!=[1,2,4,4] for c in exc):continue
        key=canonical(tuple(sorted(high)))
        if key in wanted:graphs.append(dict(ordinal=k,high=fmt(high),special_overlap=wanted[key]))
    assert len(graphs)==19 and len({canonical(tuple(sorted(columns(r['high'])))) for r in graphs})==19
    assert Counter(r['special_overlap'] for r in graphs)=={0:6,1:6,2:7}
    save(out/'cores.json',kept);save(out/'graphs.json',graphs)
    lines(out/'all-cores.jsonl',accepted.values());lines(out/'dominated-cores.jsonl',dominated)
    print(json.dumps(dict(archives=len(manifests),all_cores=len(accepted),minimal=len(kept),graphs=graphs)))


def enumerate_graph(index,prep,out):
    from bounds import rank
    from double import canonical,fmt
    from geometry import menu
    from match import Target,columns,check_injection
    from private import exact,splits
    from six_shapes import size_cases
    all_sources=json.loads((prep/'cores.json').read_text())
    cores=[(i,columns(r['profile'])) for i,r in enumerate(all_sources)]
    grp=json.loads((prep/'graphs.json').read_text())[index]
    high=columns(grp['high'])
    t=grp.get('special_count',2)
    assert sorted(tuple(sorted(c)) for c in high)==[(1,1,4,4)]*(6-t)+[(1,2,4,4)]*t
    stats=Counter();injections={};menus={};catalog={};layouts=[]

    @lru_cache(None)
    def obstruction(p):
        target=Target(p)
        for i,sm in cores:
            if len(sm[0])>len(p[0]) or len(sm)>len(p):continue
            hit=target.embedding(sm)
            if hit:
                check_injection(sm,p,*hit)
                record=dict(core=i,rows=hit[0],letters=hit[1])
                injections[p]=record
                return record
        return None

    @lru_cache(None)
    def options(i,pub,e,ell,df):
        choices=[]
        fee=4*ell-sum(map(rank,pub))
        assert 0<=fee<=4-2*t
        for private in exact(e,ell,fee,df):
            assert sum(rank(c)-4*(sum(c)-8) for c in private)<=fee
            face=tuple(sorted(pub+private))
            if sum(map(rank,face))>64 or sum(sum(c)>=11 for c in face)>3:continue
            if any(sum(max(0,sum(c)-8-j) for c in face)>(4-j)**2 for j in range(4)):continue
            if obstruction(canonical(face)):continue
            ext=tuple(c[:i]+(0,)+c[i:] for c in private)
            if obstruction(canonical(tuple(sorted(high+ext)))):continue
            choices.append(ext)
        name=len(menus);menus[name]=dict(face=i,public=fmt(pub),private_count=e,loss=ell,deficits=df,choices=[fmt(p) for p in choices])
        return name,choices

    for e,s,ell,pub,H in size_cases(high):
        if s>1:continue
        fees=[4*l-sum(map(rank,p)) for l,p in zip(ell,pub)]
        assert min(fees)>=0 and sum(fees)==4-2*t
        stats['coarse_sizes']+=1
        menus_by_face=[menu(pub[i],e[i],ell[i]) for i in range(4)]
        for edge in combinations(range(4),2) if s else [()]:
            target=tuple(4*(19-e[i]-s+int(i in edge))+H[i]-65 for i in range(4))
            if min(target)<0:continue
            domains=[{v[:i]+(0,)+v[i:]:v for v in choices if all(a<=b for a,b in zip(v,target[:i]+target[i+1:]))}
                     for i,choices in enumerate(menus_by_face)]
            entries=[]
            sparse=(tuple(4 if i in edge else 0 for i in range(4)),) if s else ()
            for v in splits(domains,target):
                stats['deficit_splits']+=1
                selected=[None]*4;ids=[None]*4
                for i in sorted(range(4),key=lambda j:len(domains[j])):
                    ids[i],selected[i]=options(i,pub[i],e[i],ell[i],domains[i][v[i]])
                    if not selected[i]:break
                else:
                    stats['locally_passing_splits']+=1
                    for choices in product(*selected):
                        full=high+sparse+tuple(c for face in choices for c in face)
                        assert len(full)==25 and tuple(map(sum,zip(*full)))==(65,)*4
                        stats['oriented_locally_passing']+=1;canon=canonical(tuple(sorted(full)))
                        if canon in catalog:continue
                        catalog[canon]=obstruction(canon)
                entries.append(dict(deficits=v,menus=ids))
            if entries:
                stats['layouts']+=1;layouts.append(dict(e=e,s=s,ell=ell,edge=edge,target=target,splits=entries))
    result=[dict(profile=fmt(p),obstruction=m) for p,m in sorted(catalog.items())]
    stats['complete_before_full_cuts']=len(result)
    stats['remaining']=sum(r['obstruction'] is None for r in result)
    lines(out/'low-face-menus.jsonl',(dict(id=i,**v) for i,v in menus.items()))
    lines(out/'layouts.jsonl',layouts);lines(out/'full-tables.jsonl',result)
    lines(out/'injections.jsonl',(dict(profile=fmt(p),**v) for p,v in sorted(injections.items())))
    rec=dict(graph=grp,stats=stats,shard=index)
    save(out/'census.json',rec);print(json.dumps(rec))


def census(head,prep,parts,out):
    from double import canonical
    from match import columns,check_injection
    gs=json.loads((prep/'graphs.json').read_text());cs=json.loads((prep/'cores.json').read_text())
    all_rows=[];remaining=[];by_graph=[];seen=set()
    for i,graph in enumerate(gs):
        prefix=os.environ.get('Q25_GRAPH_PREFIX','double-graph')
        d=parts/f'{prefix}-{i}-{head}'
        assert (d/'head.txt').read_text().strip()==head and int((d/'enumerate.exit.txt').read_text())==0
        rec=json.loads((d/'census.json').read_text());assert rec['graph']==graph and rec['shard']==i
        for raw in (d/'injections.jsonl').read_text().splitlines():
            r=json.loads(raw);check_injection(columns(cs[r['core']]['profile']),columns(r['profile']),r['rows'],r['letters'])
        tables=[json.loads(raw) for raw in (d/'full-tables.jsonl').read_text().splitlines()]
        rest=0
        for t in tables:
            p=columns(t['profile']);assert t['profile'] not in seen and len(p)==25 and tuple(map(sum,zip(*p)))==(65,)*4
            seen.add(t['profile'])
            h=canonical(tuple(sorted(c for c in p if min(c)>0)))
            assert h==canonical(tuple(sorted(columns(graph['high']))))
            if t['obstruction']:
                m=t['obstruction'];check_injection(columns(cs[m['core']]['profile']),p,m['rows'],m['letters'])
            else:
                remaining.append(dict(graph=graph['ordinal'],profile=t['profile']));rest+=1
            all_rows.append(dict(graph=graph['ordinal'],**t))
        assert (len(tables),rest)==(rec['stats']['complete_before_full_cuts'],rec['stats']['remaining'])
        by_graph.append(rec)
    assert len(gs)==len(by_graph)==(40 if os.environ.get('Q25_GRAPH_PREFIX')=='six-tail-graph' else 19) and len(seen)==len(all_rows)
    shard_count=max(1,min(48,len(remaining)))
    plan=dict(head=head,tables=remaining,shards=shard_count)
    save(out/'plan.json',plan);lines(out/'all-tables.jsonl',all_rows);save(out/'graphs.json',by_graph)
    totals=dict(graphs=len(by_graph),low_face_full=len(all_rows),excluded_full=len(all_rows)-len(remaining),remaining=len(remaining),shards=shard_count)
    save(out/'counts.json',totals);print(json.dumps(totals))


def solve(part,prep,out):
    from batch import check_words
    from decide import quartet
    p=json.loads((prep/'plan.json').read_text());seen=[]
    for i,r in enumerate(p['tables']):
        if i%p['shards']!=part:continue
        folder=out/f'case-{i}'
        d=quartet(r['profile'],Path('solver/bin'),folder,900)
        assert d['profile']==r['profile'] and int((folder/'solver.exit.txt').read_text())==d['exit']
        if d['status']=='UNSAT':
            assert d['exit']==20 and int((folder/'verify.exit.txt').read_text())==d['proof_exit']==0
            assert b's VERIFIED' in (folder/'verify.stdout').read_bytes() and (folder/'solver.drat.gz').is_file()
        elif d['status']=='SAT':
            assert d['exit']==10
            words=check_words(r['profile'],d['words'],d['lcs'])
            assert len(words)==4 and all(len(w)==65 for w in words)
        else:assert d['status']=='UNKNOWN'
        seen.append(dict(index=i,graph=r['graph'],profile=r['profile'],decision=d))
    save(out/'decisions.json',seen);print(json.dumps(Counter(r['decision']['status'] for r in seen)))


def finish(head,prep,parts,out):
    from batch import check_words
    p=json.loads((prep/'plan.json').read_text());assert p['head']==head
    records={}
    for k in range(p['shards']):
        d=parts/f'six-full-brief-{k}-{head}' if 'full_tables' in json.loads((prep/'counts.json').read_text()) else parts/f'double-report-{k}-{head}'
        assert (d/'head.txt').read_text().strip()==head and int((d/'solve.exit.txt').read_text())==0
        for r in json.loads((d/'decisions.json').read_text()):
            i=r['index'];dec=r['decision']
            assert i not in records and i%p['shards']==k and r['profile']==p['tables'][i]['profile'] and r['graph']==p['tables'][i]['graph']
            if dec['status']=='UNSAT':assert dec['exit']==20 and dec['proof_exit']==0
            elif dec['status']=='SAT':assert dec['exit']==10 and all(len(w)==65 for w in check_words(r['profile'],dec['words'],dec['lcs']))
            else:assert dec['status']=='UNKNOWN'
            records[i]=r
    assert sorted(records)==list(range(len(p['tables'])))
    graph_rows=json.loads((prep/'graphs.json').read_text());by={}
    for g in graph_rows:
        ordinal=g['graph']['ordinal'];ds=Counter(r['decision']['status'] for r in records.values() if r['graph']==ordinal)
        assert sum(ds.values())==g['stats']['remaining']
        by[ordinal]=dict(preword=g['stats'],general_word=ds)
    counts=json.loads((prep/'counts.json').read_text())
    result=dict(head=head,counts=counts,decisions=Counter(r['decision']['status'] for r in records.values()),per_graph=by)
    save(out/'results.json',result);lines(out/'decisions.jsonl',(records[i] for i in sorted(records)))
    print(json.dumps(result,separators=(',',':')))


def main():
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('--repo',type=Path,default=Path('.'));a.add_argument('--cache',type=Path,default=Path('archives'))
    a.add_argument('--out',type=Path,default=Path('evidence'));a.add_argument('--prep',type=Path,default=Path('prep'))
    a.add_argument('--parts',type=Path,default=Path('parts'))
    cmd=a.add_subparsers(dest='mode',required=True);cmd.add_parser('source')
    cmd.add_parser('graph').add_argument('index',type=int);cmd.add_parser('census').add_argument('head')
    cmd.add_parser('solve').add_argument('index',type=int);cmd.add_parser('finish').add_argument('head')
    ns=a.parse_args();configure(ns.repo.resolve()/'07-EXTREMAL/results');ns.out.mkdir(parents=True,exist_ok=True)
    if ns.mode=='source':source(ns.repo,ns.cache,ns.out)
    elif ns.mode=='graph':enumerate_graph(ns.index,ns.prep,ns.out)
    elif ns.mode=='census':census(ns.head,ns.prep,ns.parts,ns.out)
    elif ns.mode=='solve':solve(ns.index,ns.prep,ns.out)
    else:finish(ns.head,ns.prep,ns.parts,ns.out)


if __name__=='__main__':main()
