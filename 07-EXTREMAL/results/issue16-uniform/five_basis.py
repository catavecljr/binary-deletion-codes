"""Authenticate the 194 hereditary obstructions used by the five-word q=69 reduction."""
from concurrent.futures import ThreadPoolExecutor
import argparse
import gzip
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
from zipfile import ZipFile

HERE=Path(__file__).resolve().parent
PR20='1281d198d29968da6e874bc52c7ebb91dc967995'
API='repos/catavecljr/binary-deletion-codes/'


def read_json(path):
    return json.loads(path.read_text(encoding='utf8'))


def file_hash(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()


def obtain(name,item,directory,fetch):
    dest=directory/item['head']/name
    if not dest.is_file():
        if not fetch:
            raise FileNotFoundError(dest)
        dest.parent.mkdir(parents=True,exist_ok=True)
        route=API+'actions/artifacts/'+str(item['id'])
        meta=json.loads(subprocess.check_output(['gh','api',route],stderr=subprocess.PIPE,timeout=60))
        assert (meta['name']+'.zip',meta['digest'],meta['workflow_run']['head_sha'],meta['workflow_run']['id']) == (
            name,'sha256:'+item['sha256'],item['head'],item['run'])
        tmp=dest.with_suffix('.part')
        for i in range(3):
            try:
                with tmp.open('wb') as f:
                    subprocess.run(['gh','api',route+'/zip'],stdout=f,stderr=subprocess.PIPE,check=True,timeout=180)
                break
            except (subprocess.CalledProcessError,subprocess.TimeoutExpired):
                if i==2:raise
        assert file_hash(tmp)==item['sha256']
        tmp.replace(dest)
    assert file_hash(dest)==item['sha256']
    return dest


def replay(name,item,profile,member,args):
    path=obtain(name,item,args.archives,args.fetch)
    folder=args.out/str(item['id']);folder.mkdir(parents=True,exist_ok=True)
    with ZipFile(path) as z:
        assert z.read('head.txt').decode().strip()==item['head']
        r=json.loads(z.read(member))
        assert (r['profile'],r['status'])==(profile,'UNSAT')
        if member.startswith('private-case/'):
            row=r; prefix='private-case/'
        else:
            row=r['runs'][-1]; prefix='case/'+row['mode']+'/'
        assert (row['status'],row['exit'],row['proof_exit'])==('UNSAT',20,0)
        assert z.read(prefix+'solver.exit.txt').strip()==b'20' and z.read(prefix+'verify.exit.txt').strip()==b'0'
        assert b's VERIFIED' in z.read(prefix+'verify.stdout')
        with tempfile.TemporaryDirectory() as work:
            temp=Path(work)
            for filename,digest in [('instance.cnf',row['sha256']),('solver.drat',row['proof']['sha256'])]:
                with z.open(prefix+filename+'.gz') as member_data,gzip.open(member_data,'rb') as src,(temp/filename).open('wb') as dst:
                    shutil.copyfileobj(src,dst)
                assert file_hash(temp/filename)==digest
            if args.checker:
                cmd=[str(args.checker.resolve()),str(temp/'instance.cnf'),str(temp/'solver.drat'),'-t','300']
                (folder/'verify.command.json').write_text(json.dumps(cmd)+'\n')
                with (folder/'verify.stdout').open('wb') as out,(folder/'verify.stderr').open('wb') as err:
                    rc=subprocess.run(cmd,stdout=out,stderr=err,timeout=315).returncode
                (folder/'verify.exit.txt').write_text(str(rc)+'\n')
                assert rc==0 and 's VERIFIED' in (folder/'verify.stdout').read_text()
    result=dict(profile=profile,head=item['head'],source=item['id'],zip_sha256=item['sha256'],
                instance_sha256=row['sha256'],drat_sha256=row['proof']['sha256'],replayed=bool(args.checker))
    (folder/'receipt.json').write_text(json.dumps(result)+'\n')
    return result


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--archives',type=Path,required=True)
    ap.add_argument('--fetch',action='store_true')
    ap.add_argument('--checker',type=Path)
    ap.add_argument('--orbits',type=Path,required=True)
    ap.add_argument('--out',type=Path,required=True)
    args=ap.parse_args()
    catalog=read_json(HERE/'five-69-inputs.json')
    assert catalog['families']==read_json(args.orbits)['four_row_orbits']
    sources=catalog['sources']; assert len(sources)==194
    manifest=read_json(HERE/'five-proof-archives.json')
    prior=HERE.parent/'issue16-small-triples/evidence/pr20.zip'
    assert file_hash(prior)=='1070186f7afada4890d12dfd5795687d1e2b6d5335c365af04be046a059cd6e8'
    jobs=[]; count=0
    with ZipFile(prior) as z:
        assert z.read('head.txt').decode().strip()==PR20
        tables={f:z.read('result/'+f).splitlines() for f in ('coverage.jsonl','four.jsonl')}
        for profile,ref in sources.items():
            if ref['head']==PR20:
                r=json.loads(tables[ref['file']][ref['line']-1])
                assert r['core']==profile and r['status']=='UNSAT'
                count+=1
            else:
                item=manifest[ref['archive']]
                assert item['head']==ref['head']
                jobs.append((ref['archive'],item,profile,ref['file'],args))
    assert count==168 and len(jobs)==len(manifest)==26
    with ThreadPoolExecutor(max_workers=3) as pool:
        futures=[pool.submit(replay,*job) for job in jobs]
        rows=[f.result() for f in futures]
    print(json.dumps(dict(pr20=count,additional=len(rows),replayed=sum(r['replayed'] for r in rows),orbits=len(catalog['families']))))
