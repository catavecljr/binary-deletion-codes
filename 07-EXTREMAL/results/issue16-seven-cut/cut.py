from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile
import json,sys,io,subprocess,os,concurrent.futures
prior='716aba5cdcf6acdeeb52cfe127a924b0ecec5af7'
out=Path('evidence')
def digest(b):return sha256(b).hexdigest()
def fetch(aid,expected):
    cmd=['gh','api',f'repos/catavecljr/binary-deletion-codes/actions/artifacts/{aid}/zip']
    for _ in range(4):
        r=subprocess.run(cmd,capture_output=True)
        print(cmd,r.returncode,digest(r.stdout),flush=True)
        if not r.returncode and digest(r.stdout)==expected:break
    else:raise RuntimeError(aid)
    z=ZipFile(io.BytesIO(r.stdout))
    for line in z.read('SHA256SUMS').decode().splitlines():
        h,n=line.split(maxsplit=1)
        assert digest(z.read(n.removeprefix('./')))==h
    assert z.read('head.txt').decode().strip()==prior
    return z
def prepare():
    z=fetch(17109063570,'0ad1be038cc7d465c471a8a21567915f3aa4b9736e17bdb2982b709dc5e87fcf')
    cov=json.loads(z.read('coverage.json'))
    assert int(z.read('collect.exit.txt'))==0 and cov['head']==prior and not cov['unexamined']
    assert cov['histograms']==19083 and cov['candidate_count']==526108
    plan=fetch(17105729418,'96b6b15c6fcfd1ab0c2b5cbef4cf5e9cb938f834d2ff0952460bf5b381c40022')
    types=plan.read('types.txt').decode().splitlines()
    assert len(types)==len(set(types))==19083
    index=json.loads(Path(__file__).with_name('h11index.json').read_bytes())
    assert len(index)==len(cov['parts'])==96
    def read(i):
        raw=fetch(*index[i])
        part=json.loads(raw.read('part.json'))
        assert part==cov['parts'][i] and part['part']==i
        assert part['exit']==int(raw.read('search.exit.txt'))==int(raw.read('verify.exit.txt'))==0
        assert part['complete']==[k for k,n in part['boundaries']]==list(range(i,19083,96))
        data=raw.read('search.stdout')
        assert digest(data)==part['raw']
        rows=data.decode().splitlines()
        start=0
        for k,n in part['boundaries']:
            assert start<=n<=len(rows)
            block=[]
            for j in range(start,n):
                cols=rows[j].split()
                assert len(cols)==14 and all(len(c)==4 and set(c)<=set('01234') for c in cols)
                assert sorted(''.join(sorted(c)) for c in cols)==types[k].split()
                assert sum('0' not in c for c in cols)==11 and all(sum(map(int,row))==40 for row in zip(*cols))
                block.append(' '.join(cols))
            blocks[k]=(start,block)
            start=n
        assert start==len(rows)==part['rows']
    blocks={}
    with concurrent.futures.ThreadPoolExecutor(4) as pool:list(pool.map(read,range(96)))
    assert sorted(blocks)==list(range(19083))
    seen=set()
    with (out/'tables.txt').open('w') as tables,(out/'origin.tsv').open('w') as f:
        print('id','histogram','offset','shard','source_line',sep='\t',file=f)
        for k in range(19083):
            start,block=blocks[k]
            for t,row in enumerate(block):
                print(len(seen),k,t,k%96,start+t,sep='\t',file=f)
                print(row,file=tables)
                seen.add(row)
    assert len(seen)==526108
def verify():
    live=list(map(int,(out/'remaining.txt').read_text().splitlines()))
    ids=[]
    tables=(out/'tables.txt').read_text().splitlines()
    with (out/'cut.tsv').open() as f:
        for line in f:
            x=list(map(int,line.split()))
            i,s=x[0],x[1:8]
            assert sorted(set(s))==s and len(s)==7 and 0<=min(s)<=max(s)<14
            c=tables[i].split()
            assert [sum(int(c[j][r]) for j in s) for r in range(4)]==x[8:] and min(x[8:])>=21
            ids.append(i)
    assert ids==sorted(ids) and live==sorted(live)
    assert len(tables)==526108 and sorted(ids+live)==list(range(526108))
    assert list(map(int,(out/'screen.stdout').read_text().split()))==[526108,len(ids),len(live)]
    result=dict(head=os.environ['GITHUB_SHA'],source=prior,histograms=19083,total=len(tables),
                conditional_on='PR 34 seven-letter upper bound 20',cut=len(ids),remaining=len(live),
                numbering='zero based histogram then original emission order; all columns and offsets zero based',
                witness='id, seven column indices, four row sums',sha256={n:digest((out/n).read_bytes())
                for n in ['origin.tsv','tables.txt','cut.tsv','remaining.txt']})
    print(json.dumps(result))
    (out/'summary.json').write_text(json.dumps(result)+'\n')
if __name__=='__main__':{'prepare':prepare,'verify':verify}[sys.argv[1]]()
