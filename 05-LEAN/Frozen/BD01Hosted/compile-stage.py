from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import subprocess, sys, time
root=Path(__file__).resolve().parent
name=sys.argv[1]
workers=int(sys.argv[2])
stages=sys.argv[3:]
logdir=root/'logs'/name
logdir.mkdir(parents=True,exist_ok=True)
def build(m):
    if (root/(m+'.olean')).is_file():
        return
    start=time.monotonic()
    print('start',m,flush=True)
    with (logdir/(m+'.log')).open('wb') as log:
        res=subprocess.run([sys.executable,'-B',root/'run-lean.py','-o',m+'.olean',m+'.lean'],
                           stdout=log,stderr=subprocess.STDOUT)
    print('exit',res.returncode,m,f'{time.monotonic()-start:.2f}s',flush=True)
    if res.returncode:
        print((logdir/(m+'.log')).read_text(encoding='utf-8',errors='replace')[-4000:])
        raise SystemExit(res.returncode)
for stage in stages:
    category,mode=stage.split(':')
    p=root/(name+'-'+category+'.txt')
    chosen=p.read_text().splitlines() if p.is_file() else [category]
    if mode=='parallel':
        with ThreadPoolExecutor(max_workers=workers) as pool:
            list(pool.map(build,chosen))
    else:
        for m in chosen:
            build(m)
