from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile
import subprocess, json, io, concurrent.futures
source='1bdb1f7225e596974871415ccfc720334fa2f866'
items=json.loads(Path(__file__).with_name('sixinputs.json').read_bytes())
assert set(items)=={'plan'}|{f'brief-{i}' for i in range(128)}
def download(k):
    aid,digest=items[k]
    cmd=['gh','api',f'repos/catavecljr/binary-deletion-codes/actions/artifacts/{aid}/zip']
    for i in range(3):
        r=subprocess.run(cmd,capture_output=True)
        print(json.dumps([k,cmd,r.returncode,sha256(r.stdout).hexdigest()]),flush=True)
        if r.returncode==0 and sha256(r.stdout).hexdigest()==digest:break
    else:raise RuntimeError(k)
    dest=Path('prep') if k=='plan' else Path('briefs')/f'sevsix-{k}-{source}'
    dest.mkdir(parents=True,exist_ok=True)
    with ZipFile(io.BytesIO(r.stdout)) as z:
        assert z.read('head.txt').decode().strip()==source
        if k=='plan':
            for line in z.read('SHA256SUMS').decode().splitlines():
                h,n=line.split(maxsplit=1)
                assert sha256(z.read(n.removeprefix('./'))).hexdigest()==h
            for step in ('prepare','qualify','embed'): assert int(z.read(step+'.exit.txt'))==0
        else:assert int(z.read('solve.exit.txt'))==0
        z.extractall(dest)
with concurrent.futures.ThreadPoolExecutor(4) as pool:list(pool.map(download,items))
