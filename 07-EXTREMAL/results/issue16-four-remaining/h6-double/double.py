"""Rebuild the two double-exceptional six-high families, complete spectra and local injections."""
from argparse import ArgumentParser
from collections import Counter
from functools import lru_cache
from hashlib import sha256
from itertools import combinations,permutations,product
from pathlib import Path
from zipfile import ZipFile
import json
import sys

HERE=Path(__file__).resolve().parent
KINDS=('1134+1134','1134+1244')
def fmt(p):return ' '.join(''.join(map(str,c)) for c in p)


@lru_cache(None)
def canonical(p):
    return min(tuple(sorted(tuple(c[i] for i in per) for c in p)) for per in permutations(range(len(p[0]))))


def verified(repo,ci,pool):
    sources=json.loads(pool.read_text());man=json.loads((HERE/'archives.json').read_text())
    used={};keys={}
    for row in man:
        f=repo/row['repo_path'] if 'repo_path' in row else ci/row['head']/row['archive']
        assert sha256(f.read_bytes()).hexdigest()==row['sha256']
        with ZipFile(f) as z:
            assert z.read('head.txt').decode().strip()==row['head']
            for key,src in sources.items():
                if src.get('group','pr20')!=row.get('group','pr20'):continue
                if 'elementary' in src:assert key=='444 444'
                elif 'index' in src:
                    n=src['member']
                    if n not in used:used[n]=z.read(n).splitlines()
                    r=json.loads(used[n][src['index']]);r=r.get('result',r)
                    assert r['status']=='UNSAT' and r.get('core',r['profile'])==key
                else:
                    n=src['member'];v=json.loads(z.read(n));tag=n.rsplit('/',1)[0]+'/'
                    assert v.get('mode','word')=='word' and key in v.get('profiles',[v.get('profile')]) and v['status']=='UNSAT'
                    assert v['exit']==int(z.read(tag+'solver.exit.txt'))==20 and v['proof_exit']==int(z.read(tag+'verify.exit.txt'))==0
                    assert b's VERIFIED' in z.read(tag+'verify.stdout') and tag+'solver.drat.gz' in z.namelist()
                keys[key]=src
    assert keys.keys()==sources.keys()
    return tuple(sorted(keys,key=lambda q:(len(q.split()),sum(int(x) for x in q if x!=' '),q)))


def main():
    cli=ArgumentParser(description=__doc__);cli.add_argument('--repo',type=Path,required=True);cli.add_argument('--ci',type=Path,required=True)
    cli.add_argument('--base',type=Path,default=HERE.parent/'h6-next');cli.add_argument('--pool',type=Path,default=HERE/'kernels.json')
    cli.add_argument('--type',choices=KINDS);cli.add_argument('--ordinal',type=int);cli.add_argument('--out',type=Path);cli.add_argument('--trace',type=Path)
    cli.add_argument('--check',action='store_true');a=cli.parse_args()
    pin=json.loads((HERE/'base-files.json').read_text())
    for name,expected in pin.items():assert sha256((a.base/name).read_bytes().replace(b'\r\n',b'\n')).hexdigest()==expected
    sys.path.insert(0,str(a.base.resolve()))
    from bounds import rank
    from geometry import menu
    from match import Target,columns,check_injection
    from private import exact,splits
    from six_shapes import all_high,size_cases
    keys=verified(a.repo,a.ci,a.pool);three=[(q,columns(q)) for q in keys];assert all(len(q[0])==3 for k,q in three)
    ledger={}
    @lru_cache(None)
    def blocker(p):
        t=Target(p)
        for key,small in three:
            m=t.embedding(small)
            if m:
                check_injection(small,p,*m);ledger[p]=dict(profile=fmt(p),core=key,rows=m[0],columns=m[1]);return True
        return False
    @lru_cache(None)
    def options(i,pub,e,ell,d):
        fee=4*ell-sum(map(rank,pub));assert fee==0
        out=[]
        for priv in exact(e,ell,fee,d):
            face=tuple(sorted(pub+priv))
            if sum(map(rank,face))>64 or sum(sum(c)>=11 for c in face)>3:continue
            if any(sum(max(0,sum(c)-8-j) for c in face)>(4-j)**2 for j in range(4)):continue
            if blocker(canonical(face)):continue
            ext=tuple(c[:i]+(0,)+c[i:] for c in priv)
            out.append(ext)
        return tuple(out)
    stats=Counter();complete={}
    for k,(special,h) in enumerate(all_high()):
        typ='+'.join(sorted(''.join(map(str,sorted(c))) for c in special))
        if typ not in KINDS or a.type and a.type!=typ:continue
        stats[typ,'initial']+=1
        if a.ordinal is not None and k!=a.ordinal:continue
        for e,s,ell,pub,H in size_cases(h):
            if s>1:continue
            stats[typ,'size']+=1;ds=[menu(pub[i],e[i],ell[i]) for i in range(4)]
            if not all(ds):continue
            for edge in combinations(range(4),2) if s else [()]:
                target=tuple(4*(19-e[i]-s+int(i in edge))+H[i]-65 for i in range(4))
                if min(target)<0:continue
                pools=[{d[:i]+(0,)+d[i:]:d for d in ds[i] if all(x<=y for x,y in zip(d,target[:i]+target[i+1:]))} for i in range(4)]
                combo=list(splits(pools,target))
                if not combo:continue
                stats[typ,'edge_layouts']+=1;stats[typ,'deficits']+=len(combo);kept=False
                order=sorted(range(4),key=lambda i:len(pools[i]))
                sparse=(tuple(4 if j in edge else 0 for j in range(4)),) if s else ()
                for v in combo:
                    groups=[None]*4
                    for i in order:
                        opts=options(i,pub[i],e[i],ell[i],pools[i][v[i]])
                        if not opts:break
                        groups[i]=opts
                    else:
                        stats[typ,'passing_deficits']+=1;kept=True
                        for choice in product(*groups):
                            full=h+sparse+tuple(c for cs in choice for c in cs)
                            assert len(full)==25 and tuple(map(sum,zip(*full)))==(65,)*4
                            stats[typ,'oriented']+=1;rep=canonical(tuple(sorted(full)))
                            complete[rep]=typ,k
                if kept:stats[typ,'passing_layouts']+=1
    result=[dict(type=typ,ordinal=k,profile=fmt(p)) for p,(typ,k) in sorted(complete.items())]
    kid={q:i for i,q in enumerate(keys)}
    maps=lambda ids:''.join(format(i,'x') for i in ids)
    traces=[[fmt(p),kid[v['core']],maps(v['rows']),maps(v['columns'])] for p,v in sorted(ledger.items())]
    used={r[1] for r in traces}
    encoded=lambda rs:''.join(json.dumps(r,separators=(',',':'))+'\n' for r in rs)
    if a.out:a.out.write_text(encoded(result),encoding='ascii')
    if a.trace:a.trace.write_text(encoded(traces),encoding='ascii')
    query=json.loads((HERE/'queries.json').read_text());cover=[]
    for j,row in enumerate(result):
        p=columns(row['profile']);t=Target(p);hits=[]
        for i,q in enumerate(query):
            sm=columns(q['profile']);m=t.embedding(sm)
            if m:check_injection(sm,p,*m);hits.append(dict(query=i,rows=m[0],columns=m[1]))
        cover.append(dict(index=j,hits=hits))
    if a.out:a.out.with_suffix('.coverage.jsonl').write_text(encoded(cover),encoding='ascii')
    if a.check:
        assert not a.type and a.ordinal is None and encoded(result)==(HERE/'spectra.jsonl').read_text()
        assert encoded(cover)==(HERE/'spectra.coverage.jsonl').read_text() and all(r['hits'] for r in cover)
        assert encoded(traces)==(HERE/'injections.jsonl').read_text()
        assert [sum(row['type']==k for row in result) for k in KINDS]==[21,24]
        assert [sum(any(h['query']==i for h in r['hits']) for r in cover) for i in range(4)]==[21,14,8,2]
        assert all(len(r['hits'])==1 for r in cover)
        for p,i,rows,labels in traces:
            check_injection(columns(keys[i]),columns(p),tuple(int(x,16) for x in rows),tuple(int(x,16) for x in labels))
    print(json.dumps(dict(stats={typ:{k:v for (t,k),v in stats.items() if t==typ} for typ in KINDS},
         full=Counter(r['type'] for r in result),queries=[sum(any(h['query']==i for h in r['hits']) for r in cover) for i in range(len(query))],
         profiles=len(traces),used=len(used),uncovered=sum(not r['hits'] for r in cover)),separators=(',',':')))


if __name__=='__main__':main()
