"""Regenerate the original 40 mixed-order DIMACS files and independently verify each raw authenticated certificate."""
from hashlib import file_digest
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import argparse
import gzip
import json
import shutil
import sys

HERE=Path(__file__).resolve().parent

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('part',type=int);ap.add_argument('--repo',type=Path,default=Path('.'));ap.add_argument('--ci',type=Path,default=Path('archives'));ap.add_argument('--bin',type=Path,default=Path('solver/bin'));ap.add_argument('--out',type=Path,default=Path('evidence'))
    a=ap.parse_args();assert 0<=a.part<5
    res=a.repo.resolve()/'07-EXTREMAL/results';sys.path[:0]=[str(res/'issue16-mixed-orders'),str(res/'issue16-four-remaining'),str(res/'issue16-four-remaining/h6-next'),str(res/'issue16-four-small'),str(res/'issue16-three'),str(res/'issue16-four-coupled')]
    from batch import check_words
    from experiment import execute
    from four_orders import write,split_columns
    from formula import write as three
    from sources import collect
    man=json.loads((HERE/'mixed-artifacts.json').read_text())
    records={r['name']:r for r in man['artifacts']};head=man['head'];run=man['run']
    folder=a.ci/head;folder.mkdir(parents=True,exist_ok=True)
    def get(kind):
        meta=records[kind];name=kind+'-'+head
        collect(name,meta,folder,head,run);return folder/(name+'.zip')
    with ZipFile(get('mixed-coverage')) as z:
        assert int(z.read('combine.exit.txt'))==0
        decisions=json.loads(z.read('coverage.json'))['decisions'];assert len(decisions)==40
    results=[]
    for i in range(a.part,40,5):
        kind='mixed-proof-'+str(i);path=get(kind);p=decisions[i]['profile'];log=a.out/f'case-{i}';log.mkdir()
        with ZipFile(path) as z,TemporaryDirectory() as temp:
            assert z.read('query.exit.txt').strip()==b'0' and z.read('head.txt').decode().strip()==head
            judgment=json.loads(z.read('judgment.json'));assert judgment==decisions[i]
            source='case/result.json' if judgment['kind']=='short-three' else 'case/decision.json'
            r=json.loads(z.read(source));assert r==judgment['decision'] and r['profile']==p
            rc=int(z.read('case/solver.exit.txt'));assert rc==r['exit']
            paper=Path(temp);cnf=paper/'regenerated.cnf'
            if judgment['kind']=='short-three':three(p,'word',paper,cnf)
            else:write(tuple(c for c in split_columns(p) if sum(v>0 for v in c)>=3),cnf)
            with cnf.open('rb') as f:actual=file_digest(f,'sha256').hexdigest()
            with z.open('case/instance.cnf.gz') as f,gzip.GzipFile(fileobj=f) as stream:assert file_digest(stream,'sha256').hexdigest()==actual
            assert actual==(r['sha256'] if judgment['kind']=='short-three' else r['instance']['sha256'])
            row=dict(index=i,artifact_id=records[kind]['id'],archive_sha256=records[kind]['sha256'],profile=p,status=r['status'],exit=rc,instance_sha256=actual)
            if r['status']=='UNSAT':
                assert rc==20 and b's UNSATISFIABLE' in z.read('case/solver.stdout') and b's VERIFIED' in z.read('case/verify.stdout')
                assert r['proof_exit']==int(z.read('case/verify.exit.txt'))==0 and r['proof']['archived']
                proof=paper/'source.drat'
                with z.open('case/solver.drat.gz') as f,gzip.GzipFile(fileobj=f) as stream,proof.open('wb') as dst:shutil.copyfileobj(stream,dst)
                with proof.open('rb') as f:digest=file_digest(f,'sha256').hexdigest()
                assert digest==r['proof']['sha256']
                vc=execute(log/'verify',[str((a.bin/'drat-trim').resolve()),str(cnf),str(proof),'-t','600'],615)
                assert vc==0 and 's VERIFIED' in (log/'verify.stdout').read_text()
                row.update(proof_sha256=digest,original_proof_exit=0,replay_proof_exit=vc)
            else:
                assert r['status']=='SAT' and rc==10 and b's SATISFIABLE' in z.read('case/solver.stdout')
                row.update(words=check_words(p,r['words'],r['lcs']),lcs=r['lcs'])
            results.append(row)
    (a.out/'prior-replay.json').write_text(json.dumps(results,separators=(',',':'))+'\n')
    print(json.dumps([(r['index'],r['exit'],r.get('replay_proof_exit')) for r in results]))

if __name__=='__main__':main()
