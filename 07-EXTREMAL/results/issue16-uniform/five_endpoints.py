"""Decide or audit all positive rank-image alternatives for q=69, n=142, k=5."""
from pathlib import Path
import json
import sys

HERE=Path(__file__).resolve().parent
sys.path[:0]=[str(HERE.parent/'issue16-three'),str(HERE.parent/'issue16-small-triples')]
from combine import check_inventory,original_sha
from endpoint_cnf import parse_cols,rank_cost
from experiment import solve


def work(part,cases):
    assert 0<=part<11
    for i in range(part,len(cases),11):
        profile=cases[i]['profile']
        assert sum(map(rank_cost,parse_cols(profile)))==64
        r=solve(profile,'packing',210,Path('evidence')/f'case-{i}',Path('solver/bin'),Path('cuts/cuts'))
        assert (r['profile'],r['status'],r['exit'],r['proof_exit'])==(profile,'UNSAT',20,0)
        print(i,profile,r['status'],r['exit'],r['proof_exit'],flush=True)


def audit(head,cases):
    seen=set()
    for part in range(11):
        base=Path('five')/f'uniform-five-{part}-{head}'
        check_inventory(base,head)
        for i in range(part,len(cases),11):
            path=base/f'case-{i}'
            r=json.loads((path/'result.json').read_text())
            assert i not in seen and (r['profile'],r['status'],r['exit'],r['proof_exit'])==(cases[i]['profile'],'UNSAT',20,0)
            assert (path/'solver.exit.txt').read_text().strip()=='20' and (path/'verify.exit.txt').read_text().strip()=='0'
            assert 's VERIFIED' in (path/'verify.stdout').read_text()
            assert original_sha(path/'instance.cnf.gz')==r['sha256']
            assert original_sha(path/'solver.drat.gz')==r['proof']['sha256']
            seen.add(i)
    assert seen==set(range(22))
    print(json.dumps(dict(inputs=len(cases),unsat=len(seen),first_by_symbols={e:sum(r['e']==e for r in cases) for e in (8,9)},N68=140,N69=141,uniform_from=70)))


if __name__=='__main__':
    cases=[json.loads(s) for s in (HERE/'five-69-queries.jsonl').read_text().splitlines()]
    assert len(cases)==len({r['profile'] for r in cases})==22
    mode,arg=sys.argv[1:]
    if mode=='work':work(int(arg),cases)
    elif mode=='audit':audit(arg,cases)
    else:raise ValueError(mode)
