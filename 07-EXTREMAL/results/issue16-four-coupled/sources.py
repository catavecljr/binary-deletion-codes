"""Read the original hashed intermediate evidence and recover hereditary word obstructions."""
from concurrent.futures import ThreadPoolExecutor
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
from zipfile import ZipFile

HERE=Path(__file__).resolve().parent
API='repos/catavecljr/binary-deletion-codes/'

def collect(name,item,root,head,run):
    path=root/(name+'.zip')
    if not path.exists():
        route=API+'actions/artifacts/'+str(item['id'])
        metadata=json.loads(subprocess.check_output(['gh','api',route],timeout=60))
        assert (metadata['name'],metadata['digest'],metadata['workflow_run']['id'],metadata['workflow_run']['head_sha'])==(
            name,'sha256:'+item['sha256'],run,head)
        tmp=path.with_suffix('.part')
        for attempt in range(3):
            try:
                with tmp.open('wb') as dest:
                    subprocess.run(['gh','api',route+'/zip'],stdout=dest,check=True,timeout=180)
                break
            except (subprocess.TimeoutExpired,subprocess.CalledProcessError):
                if attempt==2:raise
        with tmp.open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==item['sha256']
        tmp.replace(path)
    with path.open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==item['sha256']
    with ZipFile(path) as z:assert z.read('head.txt').decode().strip()==head

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('archives',type=Path);ap.add_argument('old',type=Path);ap.add_argument('out',type=Path)
    args=ap.parse_args();args.archives.mkdir(parents=True,exist_ok=True)
    source=json.loads((HERE/'source-archives.json').read_text())
    head=source['head']
    with ThreadPoolExecutor(max_workers=3) as pool:
        jobs=[pool.submit(collect,n,it,args.archives,head,source['run']) for n,it in source['artifacts'].items()]
        for j in jobs:j.result()
    summary=args.out.with_suffix('.json')
    subprocess.run(['python','-B',str(HERE/'audit_hosted_middle.py'),str(args.archives),'--output',str(summary)],check=True)
    report=json.loads(summary.read_text());groups=report['parameters']
    assert [(groups[str(q)]['total'],groups[str(q)]['excluded']) for q in (12,14,17)]==[(21,21),(10,10),(15,6)]
    profiles={r['profile'] for r in report['word_queries'].values() if r['status']=='UNSAT'}
    assert len(profiles)==19
    for part in range(3):
        with ZipFile(args.archives/f'middle-probe-{part}-{head}.zip') as z:
            r=json.loads(z.read('face/result.json'))
            assert (r['status'],r['exit'],r['proof_exit'])==('UNSAT',20,0)
            assert z.read('face/solver.exit.txt').strip()==b'20' and z.read('face/verify.exit.txt').strip()==b'0'
            assert b's VERIFIED' in z.read('face/verify.stdout')
            profiles.add(r['profile'])
    profiles.update(args.old.read_text().splitlines())
    args.out.write_text(''.join(s+'\n' for s in sorted(profiles)),encoding='ascii')
    print(json.dumps(dict(head=head,original_archives=len(source['artifacts']),full_negative_profiles=len(profiles))))

if __name__=='__main__':main()
