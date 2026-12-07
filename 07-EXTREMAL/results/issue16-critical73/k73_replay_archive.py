"""Check a pinned original ZIP and extract its physical DIMACS and full original DRAT."""
from hashlib import file_digest, sha256
from pathlib import Path
from zipfile import ZipFile
import argparse
import gzip
import json
import shutil
import subprocess


def sha(path):
    with path.open('rb') as stream:
        return file_digest(stream,'sha256').hexdigest()


def extract(archive, name, target):
    with archive.open(name) as src, target.open('wb') as dst:
        shutil.copyfileobj(src,dst)


def unpack(source,target):
    with gzip.open(source,'rb') as src, target.open('wb') as dst:
        shutil.copyfileobj(src,dst)


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('case',choices=('27','28','31','33'))
    cli.add_argument('--original-zip',type=Path)
    args=cli.parse_args()
    bound=json.loads(Path(__file__).with_name('k73-replay-inputs.json').read_text())
    case=bound['cases'][args.case]
    evidence=Path('evidence')
    downloaded=Path('original.zip') if args.original_zip is None else args.original_zip
    if args.original_zip is None:
        endpoint='repos/catavecljr/binary-deletion-codes/actions/artifacts/'+str(case['artifact'])
        meta=json.loads(subprocess.check_output(['gh','api',endpoint],timeout=90))
        assert meta['name']==f"k73-joint-{args.case}-{bound['head']}"
        assert (meta['workflow_run']['head_sha'],meta['workflow_run']['id'])==(bound['head'],bound['run'])
        assert (meta['digest'],meta['size_in_bytes'])==('sha256:'+case['zip_sha256'],case['size'])
        (evidence/'original-github.json').write_text(json.dumps(meta,indent=2)+'\n')
        with downloaded.open('wb') as out:
            subprocess.run(['gh','api',endpoint+'/zip'],stdout=out,check=True,timeout=900)
    assert downloaded.stat().st_size==case['size'] and sha(downloaded)==case['zip_sha256']
    with ZipFile(downloaded) as archive:
        manifest=archive.read('SHA256SUMS')
        (evidence/'original-SHA256SUMS').write_bytes(manifest)
        entries={name.removeprefix('./'):h for h,name in
                 (s.split(maxsplit=1) for s in manifest.decode().splitlines())}
        assert set(entries)==set(archive.namelist())-{'SHA256SUMS'}
        for name,h in entries.items():
            with archive.open(name) as stream:
                assert file_digest(stream,'sha256').hexdigest()==h,name
        assert entries['proof.drat.gz']==case['proof_gz_sha256']
        assert entries['instance.cnf.gz']==case['cnf_gz_sha256']
        assert archive.read('head.txt').decode().strip()==bound['head']
        assert json.loads(archive.read('decision.json'))==dict(case=int(args.case),status='UNSAT',
                                                               solver_exit=20,cnf=case['cnf_sha256'])
        assert int(archive.read('solver.exit.txt'))==20 and int(archive.read('check.exit.txt'))==0
        assert b's VERIFIED' in archive.read('check.stdout')
        for member in ['head.txt','decision.json','solver.command.txt','solver.stdout','solver.stderr',
                       'solver.exit.txt','check.command.txt','check.stdout','check.stderr','check.exit.txt']:
            extract(archive,member,evidence/('original-'+member))
        extract(archive,'proof.drat.gz',evidence/'proof.drat.gz')
        extract(archive,'instance.cnf.gz',evidence/'instance.cnf.gz')
    proof,cnf=Path('original.drat'),Path('original.cnf')
    unpack(evidence/'proof.drat.gz',proof)
    unpack(evidence/'instance.cnf.gz',cnf)
    assert sha(cnf)==case['cnf_sha256']
    print(json.dumps(dict(case=int(args.case),original_head=bound['head'],original_run=bound['run'],
                          artifact=case['artifact'],archive_sha256=case['zip_sha256'],
                          cnf_sha256=case['cnf_sha256'],proof_gz_sha256=case['proof_gz_sha256'],
                          proof_bytes=proof.stat().st_size,proof_sha256=sha(proof),all_member_hashes=len(entries))))
