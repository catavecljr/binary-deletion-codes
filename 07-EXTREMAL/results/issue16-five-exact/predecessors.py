"""Validate all single-deletion witnesses by direct counting and prefix LCS."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import json
from formula8 import columns

def lcs(a,b):
    dp=[0]*(1+len(b))
    for x in a:
        old=dp
        dp=[0]
        for j,y in enumerate(b):
            dp.append(old[j]+1 if x==y else max(old[j+1],dp[-1]))
    return dp[-1]

def check():
    data=json.loads(Path(__file__).with_name("words.json").read_bytes())
    required={(j,r) for j,c in enumerate(columns) for r,x in enumerate(c) if x}
    assert len(data)==len(required)==29
    for j,r,words in data:
        required.remove((j,r))
        assert len(words)==4
        for i,a in enumerate(words):
            expected=Counter({k:c[i]-int((k,i)==(j,r)) for k,c in enumerate(columns)})
            assert Counter(a)==expected
        assert max(lcs(a,b) for a,b in combinations(words,2))<=4
    assert not required
    print("29 immediate predecessors verified, 174 pairs")
if __name__=="__main__":check()
