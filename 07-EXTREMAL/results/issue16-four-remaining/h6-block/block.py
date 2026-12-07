"""Exact compressed three-order SAT model for the pure-six four-word projection."""
import argparse
import gzip
import hashlib
import json
import os
from itertools import combinations,permutations
from pathlib import Path
import shutil
import sys
import tempfile


PROFILES={
    'main':(6,[(4,4,2),(4,4,2),(4,4,3),(4,4,3),(4,4,4)]),
    'sat-control':(4,[(4,4,2),(4,4,2),(4,4,3),(4,4,3),(4,4,4)]),
    'unsat-control':(1,[(4,4,4),(4,4,4)]),
}


def shape(case):
    h,p=PROFILES[case]
    full=((1,1,4,4),)*h+tuple(c+(0,) for c in p)
    small=((1,1,1),)*h+tuple(p)
    return h,full,small


def fmt(cols):return ' '.join(''.join(map(str,c)) for c in cols)


def cumulative(left,right):
    table=[[0]*(len(right)+1) for _ in range(len(left)+1)]
    for i,x in enumerate(left,1):
        for j,y in enumerate(right,1):
            table[i][j]=table[i-1][j-1]+1 if x==y else max(table[i-1][j],table[i][j-1])
    return table


def validate(cols,words):
    assert len(words)==4 and all(all(type(x) is int and 0<=x<len(cols) for x in word) for word in words)
    assert tuple(zip(*(tuple(word.count(j) for j in range(len(cols))) for word in words)))==cols
    sizes=[cumulative(a,b)[-1][-1] for a,b in combinations(words,2)];assert max(sizes)<=4
    return sizes


def restored(case,small):
    h,cols,_=shape(case);p=tuple(x for x in small[2] if x<h)
    assert p==tuple(range(h))
    c=[x for x in small[2] for _ in range(4 if x<h else 1)]
    d=[x for x in reversed(p) for _ in range(4)]
    words=[list(small[0]),list(small[1]),c,d];lcs=validate(cols,words)
    return dict(case=case,profile=fmt(cols),compressed_words=small,words=words,lcs=lcs)


def mapping(word):
    seen={};out={}
    for index,x in enumerate(word):
        k=seen.get(x,0);out[x,k]=index;seen[x]=k+1
    return out


def binary_tables(f,cols,rows,api,model,sample):
    for a,b in combinations(range(len(cols)),2):
        choices=[]
        for i,row in enumerate(rows):
            group={}
            if sample is not None:actual=''.join('0' if x==a else '1' for x in sample[i] if x in (a,b))
            for pattern in api.binary(cols[a][i],cols[b][i]):
                var=f.var();group[pattern]=var
                if sample is not None:model[var]=pattern==actual
                for lit in row.project_literals(a,b,pattern):f.clause(-var,lit)
            f.clause(*group.values());choices.append(group)
        for i,j in permutations(range(3),2):
            for pattern,var in choices[i].items():
                possible=[v for q,v in choices[j].items() if api.compatible(pattern,q)]
                if len(possible)<len(choices[j]):f.clause(-var,*possible)


def write_case(case,path,api,sample=None):
    from formula import heights
    h,full,cols=shape(case);model={}
    with tempfile.TemporaryFile('w+b') as buf:
        f=api.Formula(buf);rows=[api.Row(counts,f) for counts in zip(*cols)]
        for row in rows:row.linear(f)
        for i in range(h-1):f.clause(rows[2].lt((i,0),(i+1,0)))
        for i,j in combinations(range(h,len(cols)),2):
            if cols[i]==cols[j]:f.clause(rows[0].lt((i,0),(j,0)))
        for row in rows[:2]:
            for subset in combinations(range(h),5):
                order=subset[::-1]
                f.clause(*(api.neg(row.lt((a,0),(b,0))) for a,b in zip(order,order[1:])))
        # Same-level occurrences of any two saturated private letters reverse in A,B.
        for i,j in combinations(range(h,len(cols)),2):
            for k in range(4):
                a=rows[0].lt((i,k),(j,k));b=rows[1].lt((i,k),(j,k))
                f.clause(api.neg(a),api.neg(b));f.clause(a,b)
        if sample is not None:
            pos=[mapping(w) for w in sample]
            for s,row in enumerate(rows):
                assert set(row.events)==set(pos[s])
                for (a,b),v in row.orders.items():model[v]=pos[s][a]<pos[s][b]
        for a,b in combinations(range(3),2):
            ranks=heights(f,rows,cols,a,b)
            if sample is not None:
                prefix=cumulative(sample[a],sample[b])
                for (x,y),levels in ranks.items():
                    value=1+prefix[pos[a][x]][pos[b][y]]
                    for k,var in enumerate(levels,1):
                        if type(var) is bool:assert var==(k<=value)
                        else:model[var]=k<=value
        binary_tables(f,cols,rows,api,model,sample)
        with path.open('wb') as out:
            out.write(f'p cnf {f.nvars} {f.nclauses}\n'.encode('ascii'));buf.seek(0);shutil.copyfileobj(buf,out)
    info=dict(case=case,profile=fmt(full),contracted_profile=fmt(cols),variables=f.nvars,clauses=f.nclauses,sha256=hash_file(path))
    return info,model


def read_words(case,path,api):
    _,_,cols=shape(case)
    with tempfile.TemporaryFile('w+b') as buf:
        f=api.Formula(buf);rows=[api.Row(counts,f) for counts in zip(*cols)]
        model=api.read_model(path);small=[[ord(x)-48 for x in row.read(model)] for row in rows]
    return restored(case,small)


def hash_file(path,compressed=False):
    digest=hashlib.sha256()
    with (gzip.open(path,'rb') if compressed else path.open('rb')) as src:
        for piece in iter(lambda:src.read(1<<20),b''):digest.update(piece)
    return digest.hexdigest()


def control():
    original=('012366668888::::9999777745','4577779999::::888866660123',':978:68333322221111000069:55554444789:')
    forms=[[ord(ch)-48 for ch in row if ord(ch)-48 not in (4,5)] for row in original]
    order=tuple(dict.fromkeys(x for x in forms[2] if x<4));perm={x:i for i,x in enumerate(order)}
    convert=lambda x:perm[x] if x<4 else x-2
    rows=[[convert(x) for x in w] for w in forms]
    seen=set();third=[]
    for x in rows[2]:
        if x<4 and x in seen:continue
        seen.add(x);third.append(x)
    return [rows[0],rows[1],third]


def selftest(api):
    with tempfile.TemporaryDirectory() as td:
        folder=Path(td);file=folder/'control.cnf';small=control()
        info,model=write_case('sat-control',file,api,small)
        assert set(model)==set(range(1,info['variables']+1))
        with file.open() as src:
            assert src.readline().strip()==f"p cnf {info['variables']} {info['clauses']}"
            count=0
            for line in src:
                nums=list(map(int,line.split()));assert nums[-1]==0
                assert any(model[abs(x)]==(x>0) for x in nums[:-1]);count+=1
        assert count==info['clauses']
        f=folder/'control.model';f.write_text('s SATISFIABLE\nv '+' '.join(str(i if model[i] else -i) for i in sorted(model))+' 0\n',encoding='ascii')
        words=read_words('sat-control',f,api);assert words['compressed_words']==small
        return dict(control=info,words=words['words'],lcs=words['lcs'],checked_model_literals=len(model))


def positive_status(r,solver_log):
    return 's SATISFIABLE' in solver_log if r==10 else 's UNSATISFIABLE' in solver_log


def solve(a,api):
    from experiment import execute,compress
    if len(a.head)!=40 or any(c not in '0123456789abcdef' for c in a.head):raise ValueError('a full tested Git SHA is required')
    d=a.out.resolve();d.mkdir(parents=True)
    (d/'head.txt').write_text(a.head+'\n',encoding='ascii')
    cadical=(a.bin/'cadical').resolve();drat=(a.bin/'drat-trim').resolve()
    prep=[sys.executable,'-B',str(Path(__file__).resolve()),'--repo',str(a.repo.resolve()),'--case',a.case]
    assert execute(d/'checkout',['git','-C',str(a.repo.resolve()),'rev-parse','HEAD'],30)==0
    assert (d/'checkout.stdout').read_text().strip()==a.head
    version=execute(d/'cadical-version',[str(cadical),'--version'],30)
    script=Path(__file__)
    provenance=dict(head=a.head,run=os.getenv('GITHUB_RUN_ID'),workflow_sha=os.getenv('GITHUB_SHA'),python=sys.version,
                    cadical_sha256=hash_file(cadical),cadical_version_exit=version,drat_sha256=hash_file(drat),
                    source_sha256=hash_file(script),source_lf_sha256=hashlib.sha256(script.read_bytes().replace(b'\r\n',b'\n')).hexdigest())
    (d/'provenance.json').write_text(json.dumps(provenance)+'\n',encoding='utf-8')
    cnf=d/'instance.cnf';proof=d/'solver.drat'
    assert execute(d/'encode',[*prep,'encode',str(cnf)],300)==0
    info=json.loads((d/'encode.stdout').read_text());status='UNKNOWN'
    rc=execute(d/'solver',[str(cadical),'-t',str(a.seconds),str(cnf),str(proof)],a.seconds+20)
    info['exit']=rc
    if rc in (10,20):assert positive_status(rc,(d/'solver.stdout').read_text(encoding='ascii'))
    if rc==10:
        assert execute(d/'decode',[*prep,'decode',str(d/'solver.stdout')],60)==0
        info.update(json.loads((d/'decode.stdout').read_text()));status='SAT'
    elif rc==20:
        check=execute(d/'verify',[str(drat),str(cnf),str(proof),'-t',str(a.proof_seconds)],a.proof_seconds+20)
        info['proof_exit']=check
        if check==0 and 's VERIFIED' in (d/'verify.stdout').read_text():status='UNSAT'
    info['instance']=compress(cnf,True);assert info['instance']['sha256']==info['sha256']
    if proof.exists():info['proof']=compress(proof,rc==20)
    info['status']=status
    (d/'result.json').write_text(json.dumps(info)+'\n',encoding='ascii')
    print(json.dumps(info))
    if a.case=='sat-control' and status!='SAT' or a.case=='unsat-control' and status!='UNSAT':return 2
    return 0 if status in ('SAT','UNSAT') else 2


def audit(a,api):
    d=a.out.resolve();info=json.loads((d/'result.json').read_text());prov=json.loads((d/'provenance.json').read_text())
    assert prov['head']==(d/'head.txt').read_text().strip()==a.head and info['case']==a.case
    assert prov['source_lf_sha256']==hashlib.sha256(Path(__file__).read_bytes().replace(b'\r\n',b'\n')).hexdigest()
    assert int((d/'checkout.exit.txt').read_text())==0 and (d/'checkout.stdout').read_text().strip()==a.head
    assert int((d/'encode.exit.txt').read_text())==0 and info['sha256']==info['instance']['sha256']==hash_file(d/'instance.cnf.gz',True)
    with tempfile.TemporaryDirectory() as td:
        tmp=Path(td);f=tmp/'rebuilt.cnf';regen,_=write_case(a.case,f,api)
        assert all(info[k]==v for k,v in regen.items())
        rc=info['exit'];assert rc==int((d/'solver.exit.txt').read_text()) and positive_status(rc,(d/'solver.stdout').read_text())
        if info['status']=='SAT':
            assert rc==10 and int((d/'decode.exit.txt').read_text())==0
            decoded=read_words(a.case,d/'solver.stdout',api);assert all(info[k]==v for k,v in decoded.items())
        elif info['status']=='UNSAT':
            assert rc==20 and info['proof_exit']==int((d/'verify.exit.txt').read_text())==0 and 's VERIFIED' in (d/'verify.stdout').read_text()
            assert info['proof']['sha256']==hash_file(d/'solver.drat.gz',True)
            if a.bin:
                from experiment import execute
                proof=tmp/'solver.drat'
                with gzip.open(d/'solver.drat.gz','rb') as src,proof.open('wb') as dst:shutil.copyfileobj(src,dst)
                check=execute(tmp/'verify',[str((a.bin/'drat-trim').resolve()),str(f),str(proof),'-t',str(a.proof_seconds)],a.proof_seconds+20)
                assert check==0 and 's VERIFIED' in (tmp/'verify.stdout').read_text()
        else:raise ValueError('run contains no verified decision')
    return dict(head=a.head,case=a.case,status=info['status'],solver_exit=rc,sha256=info['sha256'],checked_proof_again=bool(a.bin and rc==20))


def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--repo',type=Path,required=True);ap.add_argument('--case',choices=PROFILES,default='main')
    sub=ap.add_subparsers(dest='mode',required=True);sub.add_parser('selftest')
    sub.add_parser('encode').add_argument('path',type=Path);sub.add_parser('decode').add_argument('path',type=Path)
    for cmd in ('solve','audit'):
        group=sub.add_parser(cmd);group.add_argument('--out',type=Path,required=True);group.add_argument('--bin',type=Path,required=cmd=='solve')
        group.add_argument('--head',default=os.getenv('GITHUB_SHA'),required=not bool(os.getenv('GITHUB_SHA')))
        group.add_argument('--proof-seconds',type=int,default=900)
        if cmd=='solve':group.add_argument('--seconds',type=int,default=900)
    a=ap.parse_args();sys.path.insert(0,str(a.repo.resolve()/'07-EXTREMAL/results/issue16-three'))
    import endpoint_cnf as api
    if a.mode=='selftest':result=selftest(api)
    elif a.mode=='encode':result=write_case(a.case,a.path,api)[0]
    elif a.mode=='decode':result=read_words(a.case,a.path,api)
    elif a.mode=='audit':result=audit(a,api)
    else:return solve(a,api)
    print(json.dumps(result));return 0


if __name__=='__main__':raise SystemExit(main())
