"""Solve selected three-row embeddings and four-row couplings and independently verify all witnesses."""
from collections import Counter
from itertools import combinations
import json
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
sys.path[:0]=[str(HERE.parent/'issue16-four-small'),str(HERE.parent/'issue16-three')]
from experiment import solve as solve_face
from four_orders import solve as solve_four
from audit_hosted_middle import check_words,lcs

part=int(sys.argv[1]);parts=12
cases=json.loads((HERE/'queries.json').read_text())
assert 0<=part<parts and len(cases)==len({(r['mode'],r['profile']) for r in cases})
with Path('evidence/decisions.jsonl').open('w') as dest:
    for i in range(part,len(cases),parts):
        item=cases[i];path=Path('evidence')/f'case-{i}';s=item['profile']
        if item['mode']=='face':
            r=solve_face(s,'word',190,path,Path('solver/bin'),Path('.'))
            if r['status']=='SAT':check_words(s,r['words'])
        elif item['mode']=='quartet':
            r=solve_four(s,Path('solver/bin'),path,240)
            if r['status']=='SAT':
                words=r['words'];cols=[tuple(map(int,c)) for c in s.split()]
                assert len(words)==4
                for row,w in enumerate(words):
                    assert Counter(w)==+Counter({c:v[row] for c,v in enumerate(cols)})
                assert [lcs(a,b) for a,b in combinations(words,2)]==r['lcs'] and max(r['lcs'])<=4
        else:raise ValueError(item['mode'])
        if r['status']=='UNSAT':assert (r['exit'],r['proof_exit'])==(20,0)
        line=dict(index=i,mode=item['mode'],uses=item['uses'],**{k:r[k] for k in ('profile','exit','status','proof_exit','words') if k in r})
        print(json.dumps(line),file=dest,flush=True)
        print(i,item['mode'],r['status'],flush=True)
