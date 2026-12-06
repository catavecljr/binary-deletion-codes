"""Rebuild the four-word CNF for every group, replay the original DRAT, and audit the complete endpoints."""
from collections import Counter,defaultdict
import gzip
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from zipfile import ZipFile

HERE=Path(__file__).resolve().parent
sys.path[:0]=[str(HERE.parent/'issue16-four-coupled'),str(HERE.parent/'issue16-four-small'),str(HERE.parent/'issue16-three')]
from sources import collect
from profile_batch import encode
from experiment import execute,solve
from audit_hosted_middle import check_words

MANIFEST=json.loads((HERE/'order-archives.json').read_text())
OLD=MANIFEST['head']

def get(entry):
    root=Path('archives');root.mkdir(exist_ok=True)
    collect(entry['name'],entry,root,OLD,MANIFEST['run'])
    return root/(entry['name']+'.zip')

def digest(path):
    with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()

def replay(part):
    entry=MANIFEST['shards'][part]
    found=[]
    with ZipFile(get(entry)) as z:
        assert z.read('head.txt').decode().strip()==OLD
        receipt=[json.loads(s) for s in z.read('raw/decisions.jsonl').splitlines()]
        for row in receipt:
            j=row['group'];folder=Path('evidence')/f'group-{j}';folder.mkdir()
            assert j%20==part and (row['status'],row['exit'],row['proof_exit'])==('UNSAT',20,0)
            prefix=f'raw/group-{j}/'
            assert int(z.read(prefix+'solver.exit.txt'))==20 and int(z.read(prefix+'verify.exit.txt'))==0
            assert b's VERIFIED' in z.read(prefix+'verify.stdout')
            assert all(len(s.split())==row['q'] and all(sum(int(c[i]) for c in s.split())==row['n'] for i in range(4)) for s in row['profiles'])
            with tempfile.TemporaryDirectory() as tmp:
                tmp=Path(tmp);cnf=tmp/'instance.cnf';proof=tmp/'solver.drat'
                encode(row['profiles'],cnf)
                assert digest(cnf)==row['instance']['sha256']
                for name,key in [('instance.cnf','instance'),('solver.drat','proof')]:
                    with z.open(prefix+name+'.gz') as raw,gzip.GzipFile(fileobj=raw) as data:
                        if key=='instance':
                            assert hashlib.file_digest(data,'sha256').hexdigest()==row[key]['sha256']
                        else:
                            with proof.open('wb') as f:shutil.copyfileobj(data,f)
                            assert digest(proof)==row[key]['sha256']
                code=execute(folder/'verify',[str(Path('solver/bin/drat-trim').resolve()),str(cnf),str(proof),'-t','360'],380)
                assert code==0 and 's VERIFIED' in (folder/'verify.stdout').read_text()
            found.append({k:row[k] for k in ('q','n','group','profiles','instance','proof')})
    (Path('evidence')/'verified.json').write_text(json.dumps(dict(source=entry,groups=found))+'\n')
    print(json.dumps(dict(part=part,groups=len(found),profiles=sum(len(r['profiles']) for r in found))))

def norm(line):return ' '.join(line.split())

def indexed():
    # Only the first four parameters have full coverage of their original enumeration.
    source=MANIFEST['lift']
    with ZipFile(get(source)) as z:
        assert int(z.read('enumerate.exit.txt'))==0 and b'final_orbits=32482' in z.read('enumerate.stderr')
        tables={(7,22):{norm(s) for s in z.read('enumerate.stdout').decode().splitlines() if s.strip()}}
    assert len(tables[7,22])==32482
    for q,n,label,size in [(12,36,'enumerate',21),(14,41,'fourteen',10),(17,48,'seventeen',15)]:
        seen=set()
        manifest=json.loads((HERE.parent/'issue16-four-coupled/source-archives.json').read_text())
        for p in range(12):
            name=f'middle-orient-{p}-{OLD}'
            with ZipFile(get(dict(name=name,**manifest['artifacts'][name]))) as z:
                assert int(z.read(label+'.exit.txt'))==0
                seen.update(norm(s) for s in z.read(label+'.stdout').decode().splitlines() if s.strip())
        assert len(seen)==size
        tables[q,n]=seen
    return tables

def classify(head):
    checked=defaultdict(set);ids=set()
    for p,source in enumerate(MANIFEST['shards']):
        folder=Path('parts')/f'four-cert-shard-{p}-{head}'
        assert (folder/'head.txt').read_text().strip()==head and int((folder/'verify.exit.txt').read_text())==0
        data=json.loads((folder/'verified.json').read_text())
        assert data['source']==source
        for row in data['groups']:
            j=row['group'];key=(row['q'],row['n'])
            assert j%20==p and j not in ids;ids.add(j)
            assert int((folder/f'group-{j}/verify.exit.txt').read_text())==0
            for text in row['profiles']:
                s=norm(text);assert s not in checked[key];checked[key].add(s)
    assert ids==set(range(435))
    tables=indexed()
    assert all(t==checked[k] for k,t in tables.items())
    (Path('evidence')/'coverage.json').write_text(json.dumps(dict(source_head=OLD,groups=len(ids),coverage=[
        dict(q=q,n=n,profiles=len(checked[q,n]),complete=(q,n) in tables) for q,n in sorted(checked)]))+'\n')
    print((Path('evidence')/'coverage.json').read_text().strip())

def local_face():
    target='333 344 344 444'
    r=solve(target,'word',240,Path('evidence/q19-face'),Path('solver/bin'),Path('.'))
    if r['status']=='SAT':check_words(target,r['words'])
    elif r['status']=='UNSAT':assert (r['exit'],r['proof_exit'])==(20,0)
    print(json.dumps({k:r[k] for k in ('profile','status','exit','proof_exit','words') if k in r}))

if __name__=='__main__':
    if sys.argv[1]=='part':replay(int(sys.argv[2]))
    elif sys.argv[1]=='classify':classify(sys.argv[2])
    elif sys.argv[1]=='face':local_face()
    else:raise ValueError(sys.argv)
