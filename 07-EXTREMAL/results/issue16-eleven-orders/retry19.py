"""Recheck only unresolved groups, preserving global table IDs."""
from pathlib import Path
from hashlib import file_digest
from zipfile import ZipFile
import gzip,json,sys,subprocess,shutil
from orders import prepare,verify,solve,read_live,live_digest,head,here,out
from experiment import execute
from profile_batch import encode,split_columns

previous='d220d800b02d13c51004b0a712de6603f9086197'
inputs=json.loads((here/'h11todo.json').read_bytes())
pending=sorted(map(int,inputs))
prep=Path('prep')
def get(aid,digest):
    cmd=['gh','api',f'repos/catavecljr/binary-deletion-codes/actions/artifacts/{aid}/zip']
    path=Path('original.zip')
    for _ in range(3):
        with path.open('wb') as f:rc=subprocess.run(cmd,stdout=f).returncode
        with path.open('rb') as f:dg=file_digest(f,'sha256').hexdigest()
        print(cmd,rc,dg,flush=True)
        if rc==0 and dg==digest:return ZipFile(path)
    raise RuntimeError(aid)

def plan():
    prepare()
    groups=json.loads((out/'groups.json').read_bytes())
    with get(17204577320,'52904349408b97c7992465faba454237d35e4d6bcb812375f570db309f4ecc31') as z:
        assert z.read('head.txt').decode().strip()==previous and int(z.read('collect.exit.txt'))==0
        c=json.loads(z.read('coverage.json'))
    assert c['head']==previous and c['remaining_sha256']==live_digest
    assert c['pending']==pending and len(pending)==41 and len(c['records'])==len(groups)==992
    todo={};done=0
    for j,r in enumerate(c['records']):
        assert r['group']==j and r['ids']==groups[j]
        d=r['decision']
        if j in pending:
            assert d['status']=='UNKNOWN' and len(r['ids'])==512
            if j==375:assert d['exit']==0
            else:assert d['exit']==20 and d['proof']['archived']
            todo[str(j)]=r
        else:
            assert d['status']=='UNSAT'
            verify(d,[])
            done+=len(r['ids'])
    assert done==486790 and '375' in todo
    (out/'todo.json').write_text(json.dumps(todo)+'\n')
    print('excluded, pending groups, pending tables',done,len(todo),sum(len(r['ids']) for r in todo.values()))

def replay(j,record,block):
    d=record['decision']
    folder=out/f'case-{j}'
    folder.mkdir()
    with get(*inputs[str(j)]) as z:
        assert z.read('head.txt').decode().strip()==previous
        assert int(z.read('solve.exit.txt'))==0
        assert record in json.loads(z.read('decisions.json'))
        prefix=f'case-{j}/'
        def read(n):return z.read(prefix+n)
        orig=json.loads(read('decision.json'))
        assert orig.pop('profiles')==block and orig==d
        assert int(read('solver.exit.txt'))==20 and int(read('verify.exit.txt'))==d['proof_exit']
        assert b's VERIFIED' not in read('verify.stdout').splitlines()
        for name in ['solver.command.json','solver.exit.txt','verify.command.json','verify.exit.txt','verify.stdout','verify.stderr']:
            (folder/('previous-'+name)).write_bytes(read(name))
        for n,k in [('instance.cnf','instance'),('solver.drat','proof')]:
            with z.open(prefix+n+'.gz') as blob,gzip.GzipFile(fileobj=blob) as src,open(n,'wb') as dst:
                shutil.copyfileobj(src,dst,1<<20)
            with open(n,'rb') as src:assert file_digest(src,'sha256').hexdigest()==d[k]['sha256']
    encode(list(map(split_columns,block)),Path('rebuilt.cnf'))
    with open('rebuilt.cnf','rb') as f:assert file_digest(f,'sha256').hexdigest()==d['instance']['sha256']
    rc=execute(folder/'verify',['solver/bin/drat-trim','instance.cnf','solver.drat','-t','5400'],5430)
    print('previous archive, rebuilt CNF, proof',inputs[str(j)],d['instance'],d['proof'])
    return dict(d,proof_exit=rc)

def run(j,todo,seq):
    record=todo[str(j)]
    rows=[]
    for offset in range(0,512,64 if j==375 else 512):
        ids=record['ids'][offset:offset+(64 if j==375 else 512)]
        block=[seq[t] for t in ids]
        if j==375:
            folder=out/f'split-{offset}'
            d=solve(block,Path('solver/bin'),folder,480)
            assert d.pop('profiles')==block and d['exit']==int((folder/'solver.exit.txt').read_bytes())
        else:
            folder=out/f'case-{j}'
            d=replay(j,record,block)
        if d['exit']==20:
            assert d['proof_exit']==int((folder/'verify.exit.txt').read_bytes())
            ok=d['proof_exit']==0 and b's VERIFIED' in (folder/'verify.stdout').read_bytes().splitlines()
            d['status']='UNSAT' if ok else 'UNKNOWN'
            if ok:(folder/'verified.txt').write_text('s VERIFIED\n')
        verify(d,block)
        print(j,offset,d['status'],d['exit'],d.get('proof_exit'),flush=True)
        rows.append(dict(group=j,offset=offset,ids=ids,decision=d))
    (out/'decisions.json').write_text(json.dumps(rows)+'\n')

def collect(todo,seq):
    results=[];left=[];witnesses=[]
    for j in pending:
        folder=Path('parts')/f'h11retry-brief-{j}-{head}'
        assert (folder/'head.txt').read_text().strip()==head and int((folder/'solve.exit.txt').read_text())==0
        rows=json.loads((folder/'decisions.json').read_bytes())
        assert [i for r in rows for i in r['ids']]==todo[str(j)]['ids']
        assert len(rows)==(8 if j==375 else 1)
        for k,r in enumerate(rows):
            assert r['group']==j and r['offset']==64*k and len(r['ids'])==(64 if j==375 else 512)
            d=r['decision']
            if j!=375:
                original=todo[str(j)]['decision']
                assert d['instance']==original['instance'] and d['proof']==original['proof']
            verify(d,[seq[i] for i in r['ids']])
            if d['status']!='UNSAT':left+=r['ids']
            if d['status']=='SAT':witnesses.append(d)
            results.append(r)
    assert len(results)==48 and len(set(i for r in results for i in r['ids']))==20992
    result=dict(head=head,source=previous,records=results,not_excluded=sorted(left),witnesses=witnesses,
                verified_now=20992-len(left),verified_orders=507782-len(left),conditional_seven=18326)
    (out/'coverage.json').write_text(json.dumps(result)+'\n')
    print(result['verified_now'],len(left),len(witnesses))

if __name__=='__main__':
    if sys.argv[1]=='prepare':plan()
    else:
        todo=json.loads((prep/'todo.json').read_bytes())
        seq=(prep/'tables.txt').read_text().splitlines()
        assert sorted(map(int,todo))==pending and len(read_live(prep))==507782
        if sys.argv[1]=='solve':run(int(sys.argv[2]),todo,seq)
        else:
            assert sys.argv[1]=='collect'
            collect(todo,seq)
