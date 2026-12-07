"""Replay pure six parallel high letters, their full spectra and the fifteen-letter four-row obstruction."""
from argparse import ArgumentParser
from collections import Counter
from functools import lru_cache
from gzip import decompress
from hashlib import sha256
from itertools import combinations,permutations,product
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import json
import subprocess
import sys

HERE=Path(__file__).resolve().parent
HIGH=((1,1,4,4),)*6
CORE='1144 1144 1144 1144 1144 1144 4420 4420 4430 4430 4440 4402 4402 4402 4403'

def fmt(profile):return ' '.join(''.join(map(str,c)) for c in profile)

@lru_cache(None)
def canonical(p):
    return min(tuple(sorted(tuple(c[i] for i in per) for c in p)) for per in permutations(range(len(p[0]))))

def verify_sources(repo,ci,drat):
    pools=json.loads((HERE/'kernels.json').read_text());files=json.loads((HERE/'archives.json').read_text())
    seen=set();decision=None
    for r in files:
        path=repo/r['repo_path'] if 'repo_path' in r else ci/r['head']/r['archive']
        assert sha256(path.read_bytes()).hexdigest()==r['sha256']
        with ZipFile(path) as z:
            assert z.read('head.txt').decode().strip()==r['head']
            group=r['group'];lines={}
            if group=='pure':
                decision=json.loads(z.read('case/decision.json'))
                assert decision['status']=='UNSAT' and decision['profile']==CORE
                assert decision['exit']==int(z.read('case/solver.exit.txt'))==20 and b's UNSATISFIABLE' in z.read('case/solver.stdout')
                assert decision['proof_exit']==int(z.read('case/verify.exit.txt'))==0 and b's VERIFIED' in z.read('case/verify.stdout')
                assert int(z.read('query.exit.txt'))==0
                judgment=json.loads(z.read('judgment.json'))
                assert judgment['decision']==decision and judgment['profile']==CORE and judgment['q']==25 and judgment['index']==0
                with TemporaryDirectory() as td:
                    work=Path(td)
                    for name,meta in [('instance.cnf',decision['instance']),('solver.drat',decision['proof'])]:
                        raw=decompress(z.read('case/'+name+'.gz'));assert meta['archived'] and len(raw)==meta['size'] and sha256(raw).hexdigest()==meta['sha256']
                        if drat:(work/name).write_bytes(raw)
                    if drat:
                        proc=subprocess.run([str(drat.resolve()),str(work/'instance.cnf'),str(work/'solver.drat'),'-t','300'],capture_output=True,timeout=330)
                        assert proc.returncode==0 and b's VERIFIED' in proc.stdout
                continue
            for q,src in pools.items():
                if src.get('group','pr20')!=group:continue
                if 'elementary' in src:assert q=='444 444'
                elif 'index' in src:
                    m=src['member']
                    if m not in lines:lines[m]=z.read(m).splitlines()
                    d=json.loads(lines[m][src['index']]);d=d.get('result',d)
                    assert d['status']=='UNSAT' and d.get('core',d['profile'])==q
                else:
                    m=src['member'];d=json.loads(z.read(m));tag=m.rsplit('/',1)[0]+'/'
                    assert d['status']=='UNSAT' and d.get('mode','word')=='word' and q==d['profile']
                    assert int(z.read(tag+'solver.exit.txt'))==d['exit']==20 and int(z.read(tag+'verify.exit.txt'))==d['proof_exit']==0
                    assert b's VERIFIED' in z.read(tag+'verify.stdout') and tag+'solver.drat.gz' in z.namelist()
                seen.add(q)
    assert seen==set(pools) and decision
    return sorted(seen,key=lambda q:(len(q.split()),sum(int(x) for x in q if x!=' '),q))

def build(repo,ci,base,sparse,drat=None):
    for name,expected in json.loads((HERE/'base-files.json').read_text()).items():
        assert sha256((base/name).read_bytes().replace(b'\r\n',b'\n')).hexdigest()==expected
    sys.path.insert(0,str(base))
    from bounds import rank
    from geometry import menu
    from match import Target,check_injection,columns
    from private import exact,splits
    from six_shapes import size_cases
    keys=verify_sources(repo,ci,drat);pool=[(q,columns(q)) for q in keys];core=columns(CORE)
    trace={};stats=Counter();full={}
    @lru_cache(None)
    def blocked(p):
        t=Target(p)
        for q,small in pool:
            witness=t.embedding(small)
            if witness:
                check_injection(small,p,*witness);trace[fmt(p)]=[keys.index(q),*witness];return True
        return False
    @lru_cache(None)
    def choices(i,public,e,ell,deficit):
        fee=4*ell-sum(map(rank,public));out=[]
        for priv in exact(e,ell,fee,deficit):
            face=tuple(sorted(public+priv))
            if sum(map(rank,face))>64 or sum(sum(c)>=11 for c in face)>3:continue
            if any(sum(max(0,sum(c)-8-j) for c in face)>(4-j)**2 for j in range(4)):continue
            if blocked(canonical(face)):continue
            out.append(tuple(c[:i]+(0,)+c[i:] for c in priv))
        return out
    for e,s,ell,pub,H in size_cases(HIGH):
        if s not in sparse or e[0]>e[1] or e[2]>e[3]:continue
        assert ell==(6,6,2,2) and H==(6,6,24,24)
        stats[s,'sizes']+=1
        menu4=[menu(pub[i],e[i],ell[i]) for i in range(4)]
        for edge in combinations(range(4),2) if s else [()]:
            target=tuple(4*(19-e[i]-s+int(i in edge))+H[i]-65 for i in range(4))
            if min(target)<0:continue
            domains=[{d[:i]+(0,)+d[i:]:d for d in menu4[i] if all(x<=y for x,y in zip(d,target[:i]+target[i+1:]))} for i in range(4)]
            records=list(splits(domains,target))
            if not records:continue
            stats[s,'layouts']+=1;stats[s,'deficits']+=len(records)
            sparse_cols=(tuple(4 if j in edge else 0 for j in range(4)),) if s else ()
            passed=False
            for d in records:
                groups=[None]*4
                for i in sorted(range(4),key=lambda i:len(domains[i])):
                    groups[i]=choices(i,pub[i],e[i],ell[i],domains[i][d[i]])
                    if not groups[i]:break
                else:
                    passed=True;stats[s,'passing_deficits']+=1
                    for pick in product(*groups):
                        spec=HIGH+sparse_cols+tuple(c for group in pick for c in group)
                        assert len(spec)==25 and tuple(map(sum,zip(*spec)))==(65,)*4
                        stats[s,'oriented']+=1;full[canonical(tuple(sorted(spec)))]=s
            if passed:stats[s,'passing_layouts']+=1
    compiled=[]
    for p,s in sorted(full.items()):
        t=Target(p);m=t.embedding(core)
        if m:check_injection(core,p,*m)
        compiled.append(dict(profile=fmt(p),s=s,rows=m[0] if m else None,columns=m[1] if m else None))
    traces=[[q,*trace[q]] for q in sorted(trace)]
    return compiled,traces,{s:{k:v for (j,k),v in stats.items() if j==s} for s in sparse}

def lines(data):return ''.join(json.dumps(r,separators=(',',':'))+'\n' for r in data)

def main():
    ap=ArgumentParser(description=__doc__);ap.add_argument('--base',type=Path,default=HERE.parent/'h6-next-review')
    ap.add_argument('--repo',type=Path,required=True);ap.add_argument('--ci',type=Path,required=True)
    ap.add_argument('--sparse',type=int,choices=(0,1));ap.add_argument('--out',type=Path);ap.add_argument('--trace',type=Path)
    ap.add_argument('--check',action='store_true');ap.add_argument('--drat-trim',type=Path);a=ap.parse_args();use=(0,1) if a.sparse is None else (a.sparse,)
    result,traces,stats=build(a.repo.resolve(),a.ci.resolve(),a.base.resolve(),use,a.drat_trim)
    if a.out:a.out.write_text(lines(result),encoding='ascii')
    if a.trace:a.trace.write_text(lines(traces),encoding='ascii')
    if a.check:
        expected=[r for ln in (HERE/'spectra.jsonl').read_text().splitlines() if (r:=json.loads(ln))['s'] in use]
        assert lines(result)==lines(expected)
        assert all(r['rows'] and r['columns'] for r in result) and all(sum(r['s']==s for r in result)==(47,1)[s] for s in use)
        if a.sparse is None:assert lines(traces)==(HERE/'faces.jsonl').read_text()
    print(json.dumps(dict(stats=stats,spectra=len(result),covered=sum(r['rows'] is not None for r in result),private_face_witnesses=len(traces)),separators=(',',':')))

if __name__=='__main__':main()
