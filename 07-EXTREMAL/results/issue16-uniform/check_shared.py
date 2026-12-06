"""Recompute the emitted local words and the six-row endpoint by prefix dynamic programming."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import json
import sys


def lcs(a,b):
    old=[0]*(len(b)+1)
    for x in a:
        new=[0]
        for j,y in enumerate(b):
            new.append(old[j]+1 if x==y else max(old[j+1],new[-1]))
        old=new
    return old[-1]


def check(case):
    words=case['words']
    assert len(set().union(*map(set,words)))==case['q']
    assert all(max(Counter(w).values(),default=0)<=4 for w in words)
    actual=[lcs(a,b) for a,b in combinations(words,2)]
    assert actual==case['all_pair_lcs'] and max(actual)<=4
    assert [len(w) for w in words]==case['lengths']
    print(json.dumps(dict(q=case['q'],lengths=case['lengths'],pair_lcs=actual)))


if __name__=='__main__':
    ledger=json.loads(Path(sys.argv[1]).read_text())
    six=ledger['six']
    assert six['q']==141 and six['lengths']==[241]*6
    for case in ledger['blocks']+[six]:check(case)
    if len(sys.argv)>2:
        rows=json.loads(Path(sys.argv[2]).read_text())
        assert [(r['q'],r['lengths']) for r in rows]==[(68,[140]*5),(69,[141]*5)]
        for case in rows:check(case)
