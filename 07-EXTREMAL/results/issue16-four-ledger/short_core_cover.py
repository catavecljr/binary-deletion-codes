"""Read the two pinned four-high censuses and record componentwise injections of selected short kernels."""
import argparse
from collections import Counter
from hashlib import sha256
from itertools import permutations
import json
from pathlib import Path
import sys
from zipfile import ZipFile

HEAD='852a0c0ac0d86d197368a02807197e8d33437b10'
RUN=47707134533
SOURCES={
    12:(16012205945,'c9ea18f59ceb4eb3fe1f950b4c1a25b1b1d874cac581de061ec02378cddd1c73',
        'b2d99b3cb7f4caeb3ccc74d99643b88a795ee79f54d6678c15f3841b1e93f8bb',765),
    14:(16011578737,'f15f0aa31d6147aaaf473c4399e6d8afd028dd741adf07e3b33807116334110b',
        'a3e239e495559c5cd55a2427b8cc033bf626e5b4b30016b3aad7b9904f991ab3',557)
}


def tables_from(q,archives,results):
    number,h,digest,n=SOURCES[q]
    tag=f'four-high-census-{q}-{HEAD}'
    path=archives/(tag+'.zip')
    if not path.exists():
        archives.mkdir(parents=True,exist_ok=True)
        sys.path.insert(0,str((results/'issue16-four-coupled').resolve()))
        from sources import collect
        collect(tag,dict(id=number,sha256=h),archives,HEAD,RUN)
    assert sha256(path.read_bytes()).hexdigest()==h
    with ZipFile(path) as z:
        assert z.read('head.txt').decode().strip()==HEAD and int(z.read('merge.exit.txt'))==0
        raw=z.read('all-tables.txt')
        assert sha256(raw).hexdigest()==digest
        summary=json.loads(z.read('summary.json'))
        assert summary['table_hash']==digest and summary['counts']['orbits']==7880456
        tables=raw.decode().splitlines()
        assert summary['counts']['tables']==len(tables)==len(set(tables))==n
    return tables


def inject(cols,big):
    width=len(cols[0])
    for p in permutations(range(4),width):
        domains=[[j for j,b in enumerate(big) if all(c[k]<=b[r] for k,r in enumerate(p))] for c in cols]
        if not all(domains):continue
        order=sorted(range(len(cols)),key=lambda k:len(domains[k]))
        indices=[None]*len(cols)
        def assign(at,used):
            if at==len(order):return True
            k=order[at]
            for j in domains[k]:
                if j in used:continue
                indices[k]=j
                if assign(at+1,used|{j}):return True
            return False
        if assign(0,set()):
            assert len(set(indices))==len(cols)
            assert all(c[k]<=big[j][r] for c,j in zip(cols,indices) for k,r in enumerate(p))
            return dict(rows=p,letters=indices)
    return None


def parse(s):
    return tuple(tuple(map(int,c)) for c in s.split())


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('kernels',type=Path,help='one explicit three-/four-row spectrum per line')
    p.add_argument('archives',type=Path);p.add_argument('output',type=Path)
    p.add_argument('--results',type=Path,default=Path('07-EXTREMAL/results'))
    p.add_argument('--decisions',type=Path,help='directory of checked per-kernel general word solver receipts')
    a=p.parse_args()
    names=a.kernels.read_text().splitlines()
    assert len(set(names))==len(names)>0
    cores=[parse(s) for s in names]
    assert all(all(len(c)==len(k[0]) and max(c)<=4 for c in k) and len(k[0]) in (3,4) for k in cores)
    status={}
    if a.decisions:
        for path in sorted(a.decisions.rglob('*.json')):
            if path.name not in ('result.json','decision.json','judgment.json'):continue
            r=json.loads(path.read_text())
            for s in r.get('profiles',[r.get('profile')]):
                if s in names and r.get('status')=='UNSAT':
                    assert r['exit']==20 and r['proof_exit']==0
                    status[s]=dict(hash=r.get('instance',{}).get('sha256',r.get('sha256')),
                                   proof=r['proof']['sha256'],receipt=str(path))
        assert set(status)==set(names),(set(names)-set(status))
    a.output.mkdir(parents=True,exist_ok=True)
    summ={}
    for q in (12,14):
        tables=tables_from(q,a.archives,a.results)
        counter=Counter();hits=set()
        with (a.output/f'{q}-injections.jsonl').open('w') as out:
            for t,s in enumerate(tables):
                big=parse(s)
                for i,k in enumerate(cores):
                    result=inject(k,big)
                    if result:
                        hits.add(t);counter[i]+=1
                        out.write(json.dumps(dict(table=t,kernel=i,**result),separators=(',',':'))+'\n')
        remaining=[t for i,t in enumerate(tables) if i not in hits]
        (a.output/f'{q}-outside.txt').write_bytes(''.join(t+'\n' for t in remaining).encode())
        summ[q]=dict(tables=len(tables),counts=[counter[i] for i in range(len(cores))],union=len(hits),
                     outside=len(remaining),table_sha256=SOURCES[q][2])
    (a.output/'summary.json').write_text(json.dumps(dict(census_head=HEAD,census_run=RUN,
        kernels=names,negative_receipts=status,coverage=summ),indent=2)+'\n')
    print(json.dumps(summ))


if __name__=='__main__':main()
