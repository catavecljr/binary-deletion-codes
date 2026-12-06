"""Run named local face tests, literal quartet extensions, and disjunctions of full histograms."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import json
import subprocess
import sys

HERE=Path(__file__).resolve().parent
sys.path[:0]=[str(HERE.parent/'issue16-four-small'),str(HERE.parent/'issue16-three')]
from experiment import compress,execute,solve as face_solve
from four_orders import bit_lcs
from profile_batch import solve as quartet_solve
from small_witnesses import witness
from independent_words import match_chain

TARGETS=(
    '244 244 344 344 444 314',
    '244 244 344 344 444 323',
    '144 144 344 344 444 413 413 431 431',
)


def decide_face(i):
    row=face_solve(TARGETS[i],'word',300,Path('evidence')/'face',Path('solver/bin'),Path('.'))
    print(json.dumps({k:row.get(k) for k in ('profile','exit','status','proof_exit','words','lcs')}))


def five(part):
    from endpoint_cnf import rank_cost,parse_cols
    from q9_search import check_words,profile
    entries=[json.loads(s) for s in (HERE/'five-69-queries.jsonl').read_text().splitlines()]
    assert len(entries)==len({r['profile'] for r in entries})==22
    for i in range(part,len(entries),11):
        target=entries[i]['profile']
        assert sum(map(rank_cost,parse_cols(target)))==64
        for mode,seconds in [('packing',140),('word',200),('combined',240)]:
            r=face_solve(target,mode,seconds,Path('evidence')/f'five-{i}'/mode,Path('solver/bin'),Path('cuts/cuts'))
            if r['status']=='SAT':check_words(profile(target),r['words'])
            print(json.dumps(dict(index=i,mode=mode,profile=target,status=r['status'],exit=r['exit'],proof_exit=r.get('proof_exit'))),flush=True)
            if r['status'] in ('SAT','UNSAT'):break


def seven_shared(part):
    from q9_search import embedding,profile
    cases=(HERE/'q25-seven-shared.txt').read_text().splitlines()
    assert len(cases)==len(set(cases))==17
    redundant={9:5,10:5,11:6,12:7,13:8}
    for large,small in redundant.items():
        assert embedding(profile(cases[small]),profile(cases[large]))
    needed=[i for i in range(len(cases)) if i not in redundant]
    for i in needed[part::11]:
        r=face_solve(cases[i],'word',180,Path('evidence')/f'seven-shared-{i}',Path('solver/bin'),Path('.'))
        print(json.dumps(dict(index=i,profile=cases[i],status=r['status'],exit=r['exit'],proof_exit=r.get('proof_exit'))),flush=True)


def quartet_extensions(q,exe):
    words=[''.join(chr(48+x) for x in w) for w in witness(q)]
    n=len(words[0])
    for trial in range(12):
        seed=1230089+101*q+trial
        cmd=[str(exe.resolve()),str(q),str(n+1),str(seed),'100000',*words]
        result=subprocess.run(cmd,capture_output=True,text=True)
        print(json.dumps(dict(command=cmd,exit=result.returncode,stdout=result.stdout,stderr=result.stderr)),flush=True)
        result.check_returncode()
        row=json.loads(result.stdout)
        if row['status']=='SAT':
            words=row['words']
            n=row['n']
            assert all(len(w)==n and max(Counter(w).values())<=4 and all(0<=ord(c)-48<q for c in w) for w in words)
            pairs=[match_chain(a,b) for a,b in combinations(words,2)]
            assert max(pairs)<=4 and pairs==[bit_lcs(a,b) for a,b in combinations(words,2)]
            print(json.dumps(dict(q=q,n=n,words=words,pair_lcs=pairs,status='SAT')),flush=True)
            if q==16 and n==45:
                break


def pb():
    folder=Path('evidence')/'pb';folder.mkdir()
    cnf=folder/'instance.cnf'; proof=folder/'solver.drat'
    args=[sys.executable,'-B',str(HERE/'counts_cnf.py'),str(HERE.parent/'issue16-four-small'),
          str(HERE.parent/'issue16-three'),str(HERE/'q21-cuts.jsonl'),str(cnf)]
    assert execute(folder/'encode',args,240)==0
    rc=execute(folder/'solver',[str(Path('solver/bin/cadical').resolve()),'-t','500',str(cnf),str(proof)],520)
    row=dict(q=21,n=57,status='UNKNOWN',exit=rc)
    if rc==20:
        chk=execute(folder/'verify',[str(Path('solver/bin/drat-trim').resolve()),str(cnf),str(proof),'-t','600'],620)
        row['proof_exit']=chk
        if chk==0 and 's VERIFIED' in (folder/'verify.stdout').read_text():
            row['status']='UNSAT'
    elif rc==10:
        row['status']='RELAXATION_SAT'
    elif rc not in (0,124):
        raise RuntimeError(f'unexpected solver exit {rc}')
    row['instance']=compress(cnf,True)
    if proof.exists():
        row['proof']=compress(proof,rc==20)
    (folder/'result.json').write_text(json.dumps(row)+'\n')
    print(json.dumps(row),flush=True)


def orders(shard):
    root=Path('inputs'); out=Path('evidence/raw');out.mkdir()
    tasks=[]
    sizes=[]
    for q,n,width,limit in ((7,22,96,400),(8,25,72,36),(9,28,60,36),(12,36,16,128),(14,41,10,32),(17,48,16,32),(7,21,64,20),(8,24,64,20)):
        candidates=set()
        complete=True
        oriented=q in (12,14,17)
        label={14:'fourteen',17:'seventeen'}.get(q,'enumerate')
        folders=sorted(root.glob('middle-orient-*' if oriented else f'middle-lift-{q}-{n}-*'))
        assert len(folders)==(12 if oriented else 1)
        for p in folders:
            code=int((p/(label+'.exit.txt')).read_text())
            if code not in (0,3,124):
                raise ValueError('unexpected enumeration exit')
            complete &= code==0
            candidates.update(line.strip() for line in (p/(label+'.stdout')).read_text().splitlines() if line.strip())
        rows=sorted(candidates)
        sizes.append(dict(q=q,n=n,complete=complete,found=len(rows),selected=min(len(rows),width*limit)))
        for start in range(0,min(len(rows),width*limit),width):
            tasks.append((q,n,rows[start:start+width]))
    print(json.dumps(sizes),flush=True)
    with (out/'decisions.jsonl').open('w') as ledger:
        for j in range(shard,len(tasks),20):
            q,n,lines=tasks[j]
            r=quartet_solve(lines,Path('solver/bin'),out/f'group-{j}',80)
            if r['status']=='SAT':
                assert all(len(w)==n for w in r['words'])
                assert max(match_chain(a,b) for a,b in combinations(r['words'],2))<=4
            print(json.dumps(dict(q=q,n=n,group=j,**r)),file=ledger,flush=True)
            print(q,n,j,len(lines),r['status'],flush=True)


if __name__=='__main__':
    mode=sys.argv[1]
    if mode=='face':decide_face(int(sys.argv[2]))
    elif mode=='five':five(int(sys.argv[2]))
    elif mode=='seven-shared':seven_shared(int(sys.argv[2]))
    elif mode=='extend':quartet_extensions(int(sys.argv[2]),Path(sys.argv[3]))
    elif mode=='counts':pb()
    elif mode=='orders':orders(int(sys.argv[2]))
    else:raise ValueError(mode)
