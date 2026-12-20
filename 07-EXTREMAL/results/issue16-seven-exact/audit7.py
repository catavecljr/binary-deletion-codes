"""Check the original receipt partition and close its 13 undecided groups."""
from pathlib import Path
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from itertools import combinations
from zipfile import ZipFile
import io,json,os,subprocess,sys,time

here=Path(__file__).resolve().parent
out=Path('evidence')
head=os.environ['GITHUB_SHA']
index=json.loads((here/'catalog.json').read_bytes())
spec={'low':([2161,62425],22346,441,96),'five':([662462],145489,5386,96),
      'six':([2699691],426417,2960,768),'all':([3395845],379412,3928,768)}

def digest(b):return sha256(b).hexdigest()
def save(name,data):(out/name).write_text(json.dumps(data)+'\n')
def fetch(key,ref,brief=False):
    aid,want=ref
    cmd=['gh','api',f'repos/catavecljr/binary-deletion-codes/actions/artifacts/{aid}/zip']
    for i in range(5):
        r=subprocess.run(cmd,capture_output=True)
        print(json.dumps([cmd,r.returncode,digest(r.stdout)]),flush=True)
        if r.returncode==0 and digest(r.stdout)==want:break
        time.sleep(2**i)
    else:raise RuntimeError(aid)
    z=ZipFile(io.BytesIO(r.stdout))
    assert z.read('head.txt').decode().strip()==index[key]['head']
    if not brief:
        for row in z.read('SHA256SUMS').decode().splitlines():
            dg,n=row.split(maxsplit=1)
            assert digest(z.read(n.removeprefix('./')))==dg
    return z

def pending():
    with fetch('all',index['all']['summary']) as z:
        assert int(z.read('collect.exit.txt'))==0
        data=json.loads(z.read('result.json'))
        assert data['groups']==3928 and not data['witnesses']
        assert data['coverage']=={'7':{'embedded':379412,'UNSAT':3006720,'UNKNOWN':9713}}
    rows=data['unexcluded']
    assert len(rows)==13 and all(r['status']=='UNKNOWN' for r in rows)
    return {r['group']:r['ids'] for r in rows}

def batches():
    data=(here/'formula17.txt').read_bytes()
    assert digest(data)=='187197d7d56cd10fa88b3e62ec56ec722a7e3e89e4cbf4b3d9f00767c1aff470'
    return [(int(g),int(o),int(n),dg) for g,o,n,dg in map(str.split,data.decode().splitlines())]

def layer(key):
    rec=index[key]
    sizes,covered,ng,batch=spec[key]
    with fetch(key,rec['plan']) as z:
        for step in ('prepare','embed','qualify'):assert int(z.read(step+'.exit.txt'))==0
        raw=z.read('tables.txt')
        tables=raw.splitlines()
        assert len(tables)==sum(sizes)
        cores=json.loads(z.read('sources.json'))
        assert cores==json.loads((here/'cores17.json').read_bytes())
        patterns=[r['profile'].split() for r in cores]
        maps=json.loads(z.read('maps.json'))
        groups=json.loads(z.read('groups.json'))
    assert len(maps)==covered and len(groups)==ng
    offset=0
    hashes={}
    for h,count in zip({'low':[3,4],'five':[5],'six':[6],'all':[7]}[key],sizes):
        rows=tables[offset:offset+count]
        assert all(a<b for a,b in zip(rows,rows[1:]))
        hashes[h]=digest(b'\n'.join(rows)+b'\n')
        offset+=count
    used=bytearray(len(tables))
    for k,(j,perm,dest) in maps.items():
        i=int(k)
        assert 0<=i<len(tables) and not used[i] and 0<=j<len(patterns)
        used[i]=1
        cols=tables[i].decode().split()
        pat=patterns[j]
        assert len(set(perm))==len(perm)==len(pat[0]) and set(perm)<=set(range(4))
        assert len(set(dest))==len(dest)==len(pat) and set(dest)<=set(range(7))
        assert all(c[v]<=cols[d][r] for c,d in zip(pat,dest) for v,r in enumerate(perm))
    del maps
    start=j=0
    for size in sizes:
        remaining=[i for i in range(start,start+size) if not used[i]]
        for i in range(0,len(remaining),batch):
            assert groups[j]==remaining[i:i+batch]
            j+=1
        start+=size
    assert j==ng
    unknown=pending() if key=='all' else {}
    if key=='all':
        tasks=[]
        for g,ids in sorted(unknown.items()):
            assert ids==groups[g]
            for o in range(0,len(ids),96):
                sub=ids[o:o+96]
                tasks.append([g,o,sub,[tables[i].decode() for i in sub]])
        assert [(g,o,len(sub)) for g,o,sub,_ in tasks]==[b[:3] for b in batches()]
        assert len(tasks)==102 and sum(len(x[2]) for x in tasks)==9713
        save('tasks.json',tasks)
    pieces=rec['shards']
    def shard(i):
        brief,proof=pieces[i]
        with fetch(key,brief,True) as z:
            assert int(z.read('solve.exit.txt'))==0
            cases=json.loads(z.read('decisions.json'))
        assert [x['group'] for x in cases]==list(range(i,ng,len(pieces)))
        entries=[]
        for row in cases:
            g=row['group']; d=row['decision']
            assert row['ids']==groups[g]
            if g in unknown:
                assert d['status']=='UNKNOWN'
                continue
            assert (d['status'],d['exit'],d['proof_exit'])==('UNSAT',20,0)
            assert d['proof']['archived'] and d['instance']['archived']
            entries.append([g,len(groups[g]),i,d['instance']['sha256'],d['proof']['sha256']])
        return entries
    with ThreadPoolExecutor(4) as pool:entries=sorted(e for part in pool.map(shard,range(len(pieces))) for e in part)
    assert len(entries)==ng-len(unknown)
    assert sum(e[1] for e in entries)+covered+sum(map(len,unknown.values()))==len(tables)
    info=dict(head=head,source=rec['head'],tables=len(tables),hashes=hashes,embedded=covered,groups=ng,original=entries,unknown=sorted(unknown))
    save(key+'.json',info)
    print(key,len(entries),len(tables),hashes)

def rerun(part):
    sys.path.insert(0,str(here.parent/'issue16-four-small'))
    from profile_batch import solve
    tasks=json.loads(Path('prep/tasks.json').read_bytes())
    proofs=[]
    for i in range(part,102,12):
        g,o,ids,rows=tasks[i]
        folder=out/f'case-{g}-{o}'
        d=solve(rows,Path('solver/bin'),folder,600)
        assert d.pop('profiles')==rows
        assert (g,o,len(ids),d['instance']['sha256'])==batches()[i]
        assert (d['status'],d['exit'],d['proof_exit'])==('UNSAT',20,0)
        assert int((folder/'solver.exit.txt').read_text())==20 and int((folder/'verify.exit.txt').read_text())==0
        assert 's VERIFIED' in (folder/'verify.stdout').read_text().splitlines()
        assert d['proof']['archived'] and d['instance']['archived']
        proofs.append([i,g,o,ids,d])
        print(i,g,o,len(ids),d['proof']['sha256'],flush=True)
    save('checked.json',proofs)

def census():
    f=Path('evidence/enumerate.stdout')
    with f.open('rb') as src:
        hashes={h:sha256() for h in range(3,8)}
        total=sha256(); counts=Counter()
        for row in src:
            total.update(row)
            cols=row.split()
            assert len(cols)==7 and all(len(c)==4 and min(c)>=48 and max(c)<=52 for c in cols)
            assert all(sum(r)==21+48*7 for r in zip(*cols))
            h=sum(48 not in c for c in cols)
            hashes[h].update(row)
            counts[h]+=1
        assert total.hexdigest()=='f84a66101bcc9f51b1ddfbe1d947de772eeecdf77d77fecf26fcfd62f52503ee'
        assert sum(counts.values())==6822584
        save('census.json',dict(hashes={k:v.hexdigest() for k,v in hashes.items()},counts=counts,head=head))
    f.rename('rebuilt.txt')

def total():
    def read(job,name):
        d=Path('parts')/f'seven-{job}-{head}'
        assert (d/'head.txt').read_text().strip()==head and int((d/'audit.exit.txt').read_text())==0
        return json.loads((d/name).read_bytes())
    c=read('census','census.json')
    sets=[read(k,k+'.json') for k in spec]
    assert {h:v for layer in sets for h,v in layer['hashes'].items()}==c['hashes']
    tasks=read('all','tasks.json')
    checked=sorted(x for i in range(12) for x in read(str(i),'checked.json'))
    assert len(checked)==102 and len(sets[-1]['original'])==3915
    for j,(i,g,o,ids,d) in enumerate(checked):
        assert i==j and [g,o,ids]==tasks[j][:3] and (g,o,len(ids),d['instance']['sha256'])==batches()[j]
        assert (d['status'],d['exit'],d['proof_exit'])==('UNSAT',20,0)
    w,=[x['words'] for x in map(json.loads,(here.parent/'issue16-four-certificates/support3-more.jsonl').read_bytes().splitlines()) if x.get('q')==7 and x.get('n')==20 and x.get('words')]
    assert len(w)==4 and all(len(a)==20 and max(Counter(a).values())<=4 and set(a)<=set(range(7)) for a in w)
    for a,b in combinations(w,2):
        v=[0]*21
        for x in a:
            old=v;v=[0]
            for j,y in enumerate(b):v.append(old[j]+1 if x==y else max(old[j+1],v[-1]))
        assert v[-1]==4
    n=sum(x['embedded']+sum(r[1] for r in x['original']) for x in sets)+sum(len(x[3]) for x in checked)
    assert n==6822584
    save('coverage.json',dict(head=head,census=c,layers=sets,reruns=checked,lower=w,covered=n,remaining=0))
    print(n,'covered, 0 remaining, 102 fresh proofs, length 20 attained')

if __name__=='__main__':
    mode=sys.argv[1]
    if mode in spec:layer(mode)
    elif mode=='rerun':rerun(int(sys.argv[2]))
    elif mode=='census':census()
    elif mode=='total':total()
    else:raise ValueError(mode)
