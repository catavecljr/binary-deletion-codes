from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile
import json,sys,io,subprocess,os,concurrent.futures
prior='1d7ec846e191aa99376fea2192fd9399577298e0'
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
    z=fetch(17307269733,'492c4a5d39f2a7097b11a3708fe426361e44fa376277aa622ead2f50b1fc78e2')
    cov=json.loads(z.read('coverage.json'))
    assert int(z.read('collect.exit.txt'))==0 and cov['head']==prior and not cov['unexamined']
    assert cov['histograms']==101709 and cov['candidate_count']==3863550
    plan=fetch(17250690314,'2f4326e88ef0e2922598c5e065e93d4355983ecf6fb86ae8849eaa8f8e923341')
    types=plan.read('types.txt').decode().splitlines()
    assert len(types)==len(set(types))==101709
    index=json.loads(Path(__file__).with_name('h10index.json').read_bytes())
    assert len(index)==len(cov['parts'])==96
    def read(i):
        raw=fetch(*index[i])
        part=json.loads(raw.read('part.json'))
        assert part==cov['parts'][i] and part['part']==i
        assert part['exit']==int(raw.read('search.exit.txt'))==int(raw.read('verify.exit.txt'))==0
        assert part['complete']==[k for k,n in part['boundaries']]==list(range(i,101709,96))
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
                assert sum('0' not in c for c in cols)==10 and all(sum(map(int,row))==40 for row in zip(*cols))
                block.append(' '.join(cols))
            blocks[k]=(start,block)
            start=n
        assert start==len(rows)==part['rows']
    blocks={}
    with concurrent.futures.ThreadPoolExecutor(4) as pool:list(pool.map(read,range(96)))
    assert sorted(blocks)==list(range(101709))
    seen=set()
    counts=[]
    with (out/'tables.txt').open('w') as tables:
        for i in range(96):
            count=0
            for k in range(i,101709,96):
                start,block=blocks.pop(k)
                assert start==count
                for row in block:
                    print(row,file=tables)
                    seen.add(row)
                    count+=1
            counts.append(count)
    assert not blocks and len(seen)==sum(counts)==3863550
    (out/'sizes.json').write_text(json.dumps(counts)+'\n')
def verify():
    sizes=json.loads((out/'sizes.json').read_bytes())
    assert len(sizes)==96 and sizes[58]==35583
    cut=iter((out/'cut.tsv').open())
    live=iter((out/'remaining.txt').open())
    tables=iter((out/'tables.txt').open())
    row=next(cut,None)
    n=hits=0
    with (out/'columns.tsv').open('w') as f:
        print('part\trow\tcolumns',file=f)
        for part,size in enumerate(sizes):
            for j in range(size):
                table=next(tables)
                if row and row.startswith(str(n)+'\t'):
                    x=list(map(int,row.split()))
                    s=x[1:8]
                    assert sorted(set(s))==s and len(s)==7 and 0<=min(s)<=max(s)<14
                    c=table.split()
                    assert [sum(int(c[k][r]) for k in s) for r in range(4)]==x[8:] and min(x[8:])>=21
                    print(part,j,','.join(map(str,s)),sep='\t',file=f)
                    hits+=1
                    row=next(cut,None)
                else:assert int(next(live))==n
                n+=1
    assert row is None and next(live,None) is None and next(tables,None) is None
    assert [n,hits,n-hits]==[3863550,212918,3650632]==list(map(int,(out/'screen.stdout').read_text().split()))
    hashes={k:digest((out/k).read_bytes()) for k in ['columns.tsv','remaining.txt','tables.txt','sizes.json','cut.tsv']}
    assert hashes['columns.tsv']=='0ca9fdca26bb522b61978f3a24ac4821da5b702b5661a0fe7fa20bb389c44cdf',hashes
    result=dict(head=os.environ['GITHUB_SHA'],source=prior,histograms=101709,total=n,cut=hits,remaining=n-hits,
                numbering='zero based part, then original search.stdout line. Global ID is prefix sum of sizes plus local row.',
                sha256=hashes)
    print(json.dumps(result))
    (out/'summary.json').write_text(json.dumps(result)+'\n')
if __name__=='__main__':{'prepare':prepare,'verify':verify}[sys.argv[1]]()
