from pathlib import Path
import sys,json,os,re,hashlib
out=Path('evidence')
head=os.environ['GITHUB_SHA']
common=int(os.environ.get('COMMON_COUNT','11'))
params=json.loads(Path('prep/types.stdout').read_bytes())
assert common in (10,11) and (params['q'],params['n'],params['h'])==(14,40,common)
types=Path('prep/types.txt').read_text().splitlines()
assert len(types)==len(set(types))==params['histograms']
def save(n,v):(out/n).write_text(json.dumps(v)+'\n')
if sys.argv[1]=='total':
    got=[];count=0;parts=[]
    for i in range(96):
        d=Path('parts')/f'h{common}-brief-{i}-{head}'
        assert (d/'head.txt').read_text().strip()==head and int((d/'verify.exit.txt').read_text())==0
        r=json.loads((d/'part.json').read_bytes())
        assert r['part']==i and all(t%96==i for t in r['complete'])
        got.extend(r['complete']);count+=r['rows'];parts.append(r)
    assert len(set(got))==len(got) and set(got)<=set(range(len(types)))
    todo=sorted(set(range(len(types)))-set(got))
    save('coverage.json',dict(head=head,common=common,histograms=len(types),parts=parts,unexamined=todo,candidate_count=count))
    print(len(types),len(got),len(todo),count)
else:
    i=int(sys.argv[1])
    rc=int((out/'search.exit.txt').read_text())
    log=(out/'search.stderr').read_text()
    done=[(int(a),int(b)) for a,b in re.findall(r'^completed (\d+) (\d+)$',log,re.M)]
    ids=[j for j,k in done];n=done[-1][1] if done else 0
    goal=list(range(i,len(types),96))
    assert ids==goal[:len(ids)]
    if rc==0:assert ids==goal and log.strip().endswith('final_orbits='+str(n))
    else:assert rc==3 and 'local time budget: incomplete' in log
    seen=0
    with (out/'search.stdout').open() as f:
        for j,k in done:
            assert k>=seen
            for _ in range(k-seen):
                cols=next(f).split()
                assert sorted(''.join(sorted(c)) for c in cols)==types[j].split()
                assert sum('0' not in c for c in cols)==common and all(sum(map(int,row))==40 for row in zip(*cols))
            seen=k
        if rc==0:assert f.read()==''
    with (out/'search.stdout').open('rb') as f:sha=hashlib.file_digest(f,'sha256').hexdigest()
    save('part.json',dict(part=i,exit=rc,complete=ids,rows=n,boundaries=done,raw=sha))
