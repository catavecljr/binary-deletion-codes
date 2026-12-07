"""Reconstruct single-1134 and single-1344 extensions under the certified word obstructions."""
from argparse import ArgumentParser
from collections import Counter
from functools import lru_cache
from itertools import combinations,product
from pathlib import Path
from zipfile import ZipFile
import json
import sys

HERE=Path(__file__).resolve().parent

def main():
    ap=ArgumentParser(description=__doc__);ap.add_argument('--kind',choices=('1134','1344'),required=True);ap.add_argument('--ordinal',type=int)
    ap.add_argument('--out',type=Path,required=True);ap.add_argument('--pool',type=Path,required=True)
    ap.add_argument('--repo',type=Path,required=True);ap.add_argument('--ci',type=Path,required=True);ap.add_argument('--historical',type=Path,required=True)
    ap.add_argument('--include-recent',action='store_true');ap.add_argument('--check',type=Path)
    a=ap.parse_args();repo=a.repo.resolve();ci=a.ci.resolve();rem=repo/'07-EXTREMAL/results/issue16-four-remaining'
    sys.path[:0]=[str(rem/'h6-double'),str(rem/'h6-next')]
    from double import canonical,verified,fmt
    from bounds import rank
    from geometry import menu
    from match import Target,columns,check_injection
    from private import exact,splits
    from six_shapes import all_high,size_cases
    keys=verified(repo,ci,a.pool);tri=[(q,columns(q)) for q in keys];four=[]
    from hashlib import sha256
    for src in json.loads(a.historical.read_text()):
        f=ci/src['head']/(src['name']+'-'+src['head']+'.zip')
        assert sha256(f.read_bytes()).hexdigest()==src['sha256']
        with ZipFile(f) as z:
            assert z.read('head.txt').decode().strip()==src['head']
            for name,q in src['members'].items():
                directory=name.rsplit('/',1)[0]+'/';r=json.loads(z.read(name))
                assert r['profile']==q and r['status']=='UNSAT' and r['exit']==int(z.read(directory+'solver.exit.txt'))==20
                assert r['proof_exit']==int(z.read(directory+'verify.exit.txt'))==0 and b's VERIFIED' in z.read(directory+'verify.stdout')
                if name=='case-63/decision.json':continue
                p=columns(q);(tri if len(p[0])==3 else four).insert(0,(q,p))
    if a.include_recent:
        h='265bd9622b3e387a2eb102350810d294826990e1'
        zf=next((ci/h).glob('mixed-coverage-*.zip'))
        assert sha256(zf.read_bytes()).hexdigest()=='13719d6503f726922b537bb88cb693880843e1afeac02b92b46c04eb07923a18'
        with ZipFile(zf) as z:
            assert z.read('head.txt').decode().strip()==h and int(z.read('combine.exit.txt'))==0
            for r in json.loads(z.read('coverage.json'))['decisions'][:16]:
                d=r['decision'];p=columns(r['profile'])
                if d['status']=='UNSAT':
                    assert d['exit']==20 and d['proof_exit']==0
                    (tri if len(p[0])==3 else four).insert(0,(r['profile'],p))
    stats=Counter();records={};traces={}
    @lru_cache(None)
    def blocked(p):
        t=Target(p)
        for q,sm in tri:
            if (m:=t.embedding(sm)):
                check_injection(sm,p,*m);traces[fmt(p)]=dict(core=q,rows=m[0],columns=m[1]);return True
        return False
    @lru_cache(None)
    def options(i,pub,e,ell,deficit,h):
        fee=4*ell-sum(map(rank,pub));assert 0<=fee<=2
        allowed=[]
        for priv in exact(e,ell,fee,deficit):
            p=tuple(sorted(pub+priv))
            if sum(map(rank,p))>64 or sum(sum(c)>=11 for c in p)>3:continue
            if any(sum(max(0,sum(c)-8-j) for c in p)>(4-j)**2 for j in range(4)):continue
            if blocked(canonical(p)):continue
            ext=tuple(c[:i]+(0,)+c[i:] for c in priv)
            if four and any(Target(h+ext).embedding(sm) for _,sm in four):continue
            allowed.append(ext)
        return tuple(allowed)
    for k,(exception,h) in enumerate(all_high()):
        if len(exception)!=1 or ''.join(map(str,sorted(exception[0])))!=a.kind or a.ordinal is not None and k!=a.ordinal:continue
        stats['graphs']+=1
        if a.kind=='1344' and max(h.count(c) for c in h)==5:
            stats['five_aligned_previously_excluded']+=1;continue
        for e,s,ell,pub,H in size_cases(h):
            if s>1:continue
            stats['sizes']+=1;ds=[menu(pub[i],e[i],ell[i]) for i in range(4)]
            for edge in combinations(range(4),2) if s else [()]:
                target=tuple(4*(19-e[i]-s+int(i in edge))+H[i]-65 for i in range(4))
                if min(target)<0:continue
                domains=[{d[:i]+(0,)+d[i:]:d for d in ds[i] if all(b<=c for b,c in zip(d,target[:i]+target[i+1:]))} for i in range(4)]
                variants=list(splits(domains,target))
                if not variants:continue
                stats['layouts']+=1;stats['deficits']+=len(variants)
                fixed=(tuple(4 if j in edge else 0 for j in range(4)),) if s else ()
                passed=False
                for ds4 in variants:
                    faces=[None]*4
                    for i in sorted(range(4),key=lambda x:len(domains[x])):
                        faces[i]=options(i,pub[i],e[i],ell[i],domains[i][ds4[i]],h)
                        if not faces[i]:break
                    else:
                        stats['passed_deficits']+=1;passed=True
                        for selection in product(*faces):
                            p=h+fixed+tuple(c for group in selection for c in group)
                            assert len(p)==25 and tuple(map(sum,zip(*p)))==(65,)*4
                            if four and any(Target(p).embedding(sm) for _,sm in four):continue
                            stats['oriented']+=1;records[canonical(tuple(sorted(p)))]=k
                if passed:stats['passed_layouts']+=1
    out=[dict(ordinal=k,profile=fmt(p)) for p,k in sorted(records.items())]
    a.out.write_text(''.join(json.dumps(r,separators=(',',':'))+'\n' for r in out),encoding='ascii')
    a.out.with_suffix('.faces.jsonl').write_text(''.join(json.dumps(dict(profile=p,**t),separators=(',',':'))+'\n' for p,t in sorted(traces.items())),encoding='ascii')
    if a.check:
        expected=[r for ln in a.check.read_text().splitlines() if (r:=json.loads(ln))['kind']==a.kind and (a.ordinal is None or r['ordinal']==a.ordinal)]
        assert {(r['ordinal'],r['profile']) for r in expected}=={(r['ordinal'],r['profile']) for r in out},(len(expected),len(out))
    print(json.dumps(dict(stats=stats,complete=len(records),traced_faces=len(traces))))

if __name__=='__main__':main()
