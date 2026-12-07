"""Rebuild the low-private and six-high branches of the q=25, n=65 calculation."""
from argparse import ArgumentParser
from collections import Counter
from functools import lru_cache
from hashlib import sha256
from itertools import combinations_with_replacement, permutations, product
from pathlib import Path
import json

from branch_sources import HERE,load_sources
from bounds import projections,rank
from low_shapes import all_families,charge_cases,directed
from six_shapes import EDGES,all_high,size_cases,local,row_cases
from match import Target,columns,check_injection
from private import exact,splits


def fmt(p):return ' '.join(''.join(map(str,x)) for x in p)


@lru_cache(maxsize=131072)
def canon(p):
    return min(tuple(sorted(tuple(c[i] for i in perm) for c in p)) for perm in permutations(range(len(p[0]))))


def classify(base,coupled,cached):
    @lru_cache(None)
    def allowed(s):
        p=canon(s)
        if p not in cached:
            t=Target(p)
            cached[p]=not any(t.embedding(b) for b in base)
        return cached[p]
    @lru_cache(None)
    def options(pub,e,ell,d,shared,i,maxzero,low):
        fee=4*ell-sum(map(rank,pub));out=[]
        for z in range(min(maxzero,fee//3)+1):
            for cs in exact(e,ell,fee,d,z):
                p=tuple(sorted(pub+cs))
                if sum(map(rank,p))>64 or sum(sum(x)>=11 for x in p)>3:continue
                if any(sum(max(0,sum(c)-8-j) for c in p)>(4-j)**2 for j in range(4)):continue
                if not allowed(p):continue
                ext=tuple(c[:i]+(0,)+c[i:] for c in cs)
                if low:
                    t=Target(shared+ext)
                    if any(t.embedding(b) for b in coupled):continue
                out.append((ext,z))
        return out
    return options


def complete(high,e,ell,s,m,low,options):
    H=tuple(map(sum,zip(*high)))
    target=tuple(4*(25-len(high)-e[i]-s+m[i])+H[i]-65 for i in range(4))
    if min(target)<0:return
    P=tuple(tuple(sorted(c for c in ps if min(c))) for ps in zip(*(projections(v) for v in high)))
    dst=[]
    for i in range(4):
        vectors=directed(e[i],ell[i],P[i]) if low else local(P[i],e[i],ell[i])
        dst.append({d[:i]+(0,)+d[i:]:d for d in vectors if all(x<=t for x,t in zip(d,target[:i]+target[i+1:]))})
    if not all(dst):return
    limit=(2-s-sum(sum(c)==8 for c in high)) if low else 4
    if limit<0:return
    edges=[]
    for E in combinations_with_replacement(EDGES,s):
        if tuple(sum(i in pair for pair in E) for i in range(4))==m:
            edges.append(tuple(tuple(4 if j in pair else 0 for j in range(4)) for pair in E))
    for combo in splits(dst,target):
        groups=[]
        for i,v in enumerate(combo):
            cand=options(P[i],e[i],ell[i],dst[i][v],high,i,limit,low)
            if not cand:break
            groups.append(cand)
        else:
            for choice in product(*groups):
                if sum(z for p,z in choice)>limit:continue
                for E in edges:
                    p=high+E+tuple(c for ext,z in choice for c in ext)
                    assert len(p)==25 and tuple(map(sum,zip(*p)))==(65,)*4
                    yield fmt(canon(tuple(sorted(p))))


def low_branch(u,options,shard=None):
    n=0;seen=set();counts=Counter()
    for high in all_families(tuple(map(int,u))):
        n+=1
        if shard and (n-1)%shard[1]!=shard[0]:continue
        for s,ell,e in charge_cases(high):
            counts['sizes']+=1
            ms={tuple(sum(i in edge for edge in E) for i in range(4)) for E in combinations_with_replacement(EDGES,s)}
            for m in ms:
                seen.update(complete(high,e,ell,s,m,True,options))
    print(json.dumps(dict(low=u,high_orbits=n,**counts,complete=len(seen))),flush=True)
    return seen


def six_branch(what,options,shard=None):
    stats=Counter();remaining={};total=0
    for idx,(exceptional,high) in enumerate(all_high()):
        total+=1
        if shard and idx%shard[1]!=shard[0]:continue
        typ='+'.join(sorted(''.join(map(str,sorted(v))) for v in exceptional)) or '1144'
        if what not in ('sparse','all') and typ!=what:continue
        for e,s,ell,P,H in size_cases(high):
            if what=='sparse' and s<2:continue
            if what=='all' and s<2 and typ not in ('1124','1224','1334'):continue
            stats[s]+=1
            for m in row_cases(e,s,ell,P,H):
                for k in complete(high,e,ell,s,m,False,options):
                    assert s<2 and typ=='1334'
                    remaining[k]=idx
    assert total==2766
    if not shard and what in ('all','1334'):assert len(remaining)==6
    print(json.dumps(dict(six=what,high_orbits=total,eligible_sizes=dict(stats),surviving=len(remaining))),flush=True)
    return remaining


def final_check(expected,recent):
    queries=json.loads((HERE/'next-queries.json').read_text())
    bans=[(i,columns(r['profile'])) for i,r in recent.items() if r['status']=='UNSAT']
    left=[]
    for q in expected:
        p=columns(q)
        assert len(p)==25 and tuple(map(sum,zip(*p)))==(65,)*4 and all(0<=v<=4 for c in p for v in c)
        assert [sum(c) for c in p if sum(c)<8]==[7]
        t=Target(p)
        if not any(t.embedding(b) for i,b in bans):left.append(q)
    reference={json.loads(l)['profile'] for l in (HERE/'low-surviving.jsonl').read_text().splitlines()}
    assert set(left)==reference
    assert all(Target(columns(q)).embedding(columns(r['profile'])) for q in left for r in queries[:3])
    print(json.dumps(dict(low_complete=len(expected),excluded=len(expected)-len(left),remaining=len(left))),flush=True)


def collect(directory,kind):
    files=[(f,json.loads(f.read_text())) for f in directory.glob('*.meta.json')]
    runs=[(f,r) for f,r in files if r['mode']==kind]
    assert runs and all(r['shard'] is not None for f,r in runs)
    scopes={r['scope'] for f,r in runs}
    if kind=='low':assert scopes in ({'all'},{'0124','0133','0223'})
    else:assert scopes=={'all'}
    united=set()
    for scope in scopes:
        used=[(f,r) for f,r in runs if r['scope']==scope]
        widths={r['shard'][1] for f,r in used};assert len(widths)==1
        n=widths.pop();assert sorted(r['shard'][0] for f,r in used)==list(range(n))
        for f,r in used:
            assert r['schema']==1 and r['archive_manifest']==sha256((HERE/'archives.json').read_bytes()).hexdigest()
            data=(f.parent/r['output']).read_bytes()
            assert sha256(data).hexdigest()==r['sha256']
            lines=set(data.decode().splitlines());assert len(lines)==r['count'];united.update(lines)
    return united


def main():
    ap=ArgumentParser(description=__doc__);ap.add_argument('--ci',type=Path,required=True);ap.add_argument('--repo',type=Path,required=True)
    ap.add_argument('--mode',choices=['receipts','low','six','collect-low','collect-six'],required=True)
    ap.add_argument('--low',choices=['0124','0133','0223','all'],default='all');ap.add_argument('--six',choices=['sparse','1124','1224','1334','all'],default='all')
    ap.add_argument('--shard',type=int,nargs=2,metavar=('INDEX','TOTAL'));ap.add_argument('--out',type=Path);ap.add_argument('--no-hints',action='store_true')
    ap.add_argument('--collect-dir',type=Path)
    opt=ap.parse_args();base,coupled,known,recent=load_sources(opt.repo,opt.ci,not opt.no_hints)
    if opt.shard:assert 0<=opt.shard[0]<opt.shard[1]
    print(json.dumps(dict(bound_kernels=len(base),checked_hints=len(known),latest_decisions=len(recent))),flush=True)
    ref={json.loads(l)['profile'] for l in (HERE/'low-reference.jsonl').read_text().splitlines()}
    if opt.mode=='receipts':
        final_check(ref,recent);return
    if opt.mode.startswith('collect-'):
        assert opt.collect_dir
        kind=opt.mode.split('-')[1];merged=collect(opt.collect_dir,kind)
        if kind=='low':
            assert merged==ref
            final_check(merged,recent)
        else:
            assert merged==set((HERE/'six1334-reference.txt').read_text().splitlines())
            print(json.dumps(dict(six_sparse_at_least_two=0,six_1124=0,six_1224=0,six_1334=len(merged))),flush=True)
        return
    options=classify(base,coupled,known)
    if opt.mode=='low':
        seen=set();types=('0124','0133','0223') if opt.low=='all' else (opt.low,)
        for u in types:seen.update(low_branch(u,options,opt.shard))
        expected={q for q in ref if ''.join(map(str,sorted(next(c for c in columns(q) if sum(c)==7)))) in types}
        assert seen<=expected
        if not opt.shard:assert seen==expected
        if not opt.shard and opt.low=='all':final_check(seen,recent)
    else:
        seen=six_branch(opt.six,options,opt.shard)
        q=columns(json.loads((HERE/'next-queries.json').read_text())[-1]['profile'])
        assert all(Target(columns(c)).embedding(q) for c in seen)
    if opt.out:
        opt.out.write_text('\n'.join(sorted(seen))+('\n' if seen else ''),encoding='ascii')
        opt.out.with_name(opt.out.name+'.meta.json').write_text(json.dumps(dict(schema=1,mode=opt.mode,
            scope=opt.low if opt.mode=='low' else opt.six,shard=opt.shard,output=opt.out.name,
            archive_manifest=sha256((HERE/'archives.json').read_bytes()).hexdigest(),
            sha256=sha256(opt.out.read_bytes()).hexdigest(),count=len(seen)))+'\n',encoding='ascii')


if __name__=='__main__':main()
