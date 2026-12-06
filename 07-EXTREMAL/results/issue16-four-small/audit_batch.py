"""Independently partition all four-word spectra into shorter-alphabet cuts and verified DRAT groups."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import json
import sys

from audit import check_inventory, original_sha


def shorter(line):
    rows=list(zip(*[tuple(map(int,c)) for c in line.split()]))
    for selected in combinations(range(len(rows[0])),4):
        if min(sum(row[j] for j in selected) for row in rows)>12:
            return 4
    return 0


def check(head,spectra,batches):
    expected={}
    summary={}
    for q,n,total,by_four,remaining in ((5,16,2067,395,1672),(6,19,18205,5660,12545)):
        source=spectra/f'four-spectra-{q}-{n}-{head}'
        check_inventory(source,head)
        lines=(source/'targets.txt').read_text().splitlines()
        assert len(lines)==total and sorted(set(lines))==lines
        categories={line:shorter(line) for line in lines}
        assert Counter(categories.values())=={0:remaining,4:by_four}
        expected[q,n]={line for line,cut in categories.items() if not cut}
        summary[str(q)]=dict(n=n,necessary=total,subalphabet=by_four,order_profiles=remaining,groups=0)
    proved=set()
    seen_groups=set()
    for part in range(20):
        folder=batches/f'four-batch-{part}-{head}'
        check_inventory(folder,head)
        for line in (folder/'raw/decisions.jsonl').read_text().splitlines():
            row=json.loads(line)
            q,n,g=row['q'],row['n'],row['group']
            assert g%20==part and g not in seen_groups
            seen_groups.add(g)
            path=folder/'raw'/f'group-{g}'
            assert (row['status'],row['exit'],row['proof_exit'])==('UNSAT',20,0)
            assert (path/'solver.exit.txt').read_text().strip()=='20'
            assert (path/'verify.exit.txt').read_text().strip()=='0'
            assert 's VERIFIED' in (path/'verify.stdout').read_text()
            assert original_sha(path/'instance.cnf.gz')==row['instance']['sha256']
            assert original_sha(path/'solver.drat.gz')==row['proof']['sha256']
            assert row['profiles'] and len(row['profiles'])==len(set(row['profiles']))
            for profile in row['profiles']:
                key=(q,n,profile)
                assert profile in expected[q,n] and key not in proved
                proved.add(key)
            summary[str(q)]['groups']+=1
    assert proved=={(q,n,p) for (q,n),profiles in expected.items() for p in profiles}
    assert seen_groups==set(range(178))
    return summary


if __name__=='__main__':
    print(json.dumps(check(sys.argv[1],Path(sys.argv[2]),Path(sys.argv[3])),sort_keys=True))
