"""Check the two word-order archives against independently reconstructed source IDs."""
import json,io,subprocess,sys,os
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile
from concurrent.futures import ThreadPoolExecutor

here=Path(__file__).resolve().parent
out=Path('evidence')
cat=json.loads((here/'sources.json').read_bytes())
def sha(b):return sha256(b).hexdigest()
def fetch(src,name):
    a,d=src['files'][name]
    cmd=['gh','api',f'repos/catavecljr/binary-deletion-codes/actions/artifacts/{a}/zip']
    for _ in range(4):
        r=subprocess.run(cmd,capture_output=True)
        print(a,r.returncode,sha(r.stdout),flush=True)
        if not r.returncode and sha(r.stdout)==d:break
    else:raise RuntimeError(a)
    z=ZipFile(io.BytesIO(r.stdout))
    assert z.read('head.txt').decode().strip()==src['head']
    if 'SHA256SUMS' in z.namelist():
        for line in z.read('SHA256SUMS').decode().splitlines():
            dg,n=line.split(maxsplit=1)
            assert sha(z.read(n.removeprefix('./')))==dg
    return z

def coverage(src):
    z=fetch(src,'results')
    assert int(z.read('collect.exit.txt'))==0
    c=json.loads(z.read('coverage.json'))
    assert c['head']==src['head'] and not c['witnesses']
    return c

def match(src,buckets):
    def one(j):
        z=fetch(src,f'brief-{j}')
        assert int(z.read('solve.exit.txt'))==0
        assert json.loads(z.read('decisions.json'))==buckets[j]
        assert src['files'][f'raw-{j}'][0]>0
    with ThreadPoolExecutor(5) as pool:list(pool.map(one,buckets))

def proof(d):
    assert (d['status'],d['exit'],d['proof_exit'])==('UNSAT',20,0)
    for k in ('instance','proof'):
        assert d[k]['archived'] and len(bytes.fromhex(d[k]['sha256']))==32

def audit():
    assert '244 424 444' in (here.parent/'issue16-four-remaining/extension-cores.txt').read_text().splitlines()
    assert sha((out/'types.txt').read_bytes())==cat['types']
    assert sha((out/'sample.stdout').read_bytes())==cat['sample']
    fresh=json.loads((out/'summary.json').read_bytes())
    assert fresh['sha256']==cat['cut']['hashes'] and fresh['cut']==18326 and fresh['remaining']==507782
    tables=(out/'tables.txt').read_text().splitlines()
    live=list(map(int,(out/'remaining.txt').read_text().splitlines()))
    ordered=sorted(live,key=tables.__getitem__)
    groups=[ordered[i:i+512] for i in range(0,len(ordered),512)]
    a,b=cat['orders'],cat['retry']
    c=coverage(a)
    assert c['source']==cat['cut']['head'] and c['remaining_sha256']==fresh['sha256']['remaining.txt']
    assert len(groups)==len(c['records'])==992
    rows={i:[] for i in range(128)}
    todo={};done=[]
    for j,r in enumerate(c['records']):
        assert r['group']==j and r['ids']==groups[j]
        rows[j%128].append(r)
        d=r['decision']
        if d['status']=='UNSAT':
            proof(d)
            done.extend(r['ids'])
        else:
            assert d['status']=='UNKNOWN' and d['exit']==(0 if j==375 else 20)
            todo[j]=r
    assert len(done)==486790 and len(todo)==41 and sorted(todo)==c['pending']
    match(a,rows)
    z=coverage(b)
    assert z['source']==a['head'] and not z['not_excluded'] and len(z['records'])==48
    retries={j:[] for j in todo}
    for r in z['records']:retries[r['group']].append(r)
    for j,parts in retries.items():
        width=64 if j==375 else 512
        assert [r['offset'] for r in parts]==list(range(0,512,width))
        for r in parts:
            d=r['decision'];proof(d)
            k=r['offset']
            assert r['ids']==groups[j][k:k+width]
            if j!=375:assert all(d[n]==todo[j]['decision'][n] for n in ('instance','proof'))
            done.extend(r['ids'])
    match(b,retries)
    assert sorted(done)==live
    res=dict(head=os.environ['GITHUB_SHA'],source=cat['orient']['head'],histograms=19083,total=len(tables),
             seven=fresh['cut'],original=486790,rechecked=20992,remaining=len(tables)-len(done)-fresh['cut'])
    assert res['remaining']==0
    (out/'coverage.json').write_text(json.dumps(res)+'\n')
    print(json.dumps(res))
if __name__=='__main__':audit()
