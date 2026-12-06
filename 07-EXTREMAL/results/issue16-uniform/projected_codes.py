"""Save explicit critical-band words and independently check the complete pairwise LCS matrix."""
from collections import Counter
import gzip
from itertools import combinations
import json
from math import comb
from pathlib import Path
import sys
from diagonal import construct
from parity_words import common

root=Path(sys.argv[2])
if sys.argv[1]=='generate':
    for k in range(4,16):print(json.dumps(construct(k,root)))
elif sys.argv[1]=='verify':
    for k in range(4,16):
        with gzip.open(root/f'k-{k}.jsonl.gz','rt') as f:rows=[json.loads(line) for line in f]
        q=7*comb(k,3);n=24*comb(k-1,2)-int(k%3==0)
        assert len(rows)==k and all(len(w)==n and max(Counter(w).values())<=4 for w in rows)
        alphabets=list(map(set,rows))
        assert set().union(*alphabets)<=set(range(q))
        values=Counter(common(rows[i],rows[j],alphabets[i]&alphabets[j]) for i,j in combinations(range(k),2))
        assert max(values)<=4 and sum(values.values())==comb(k,2)
        print(json.dumps(dict(k=k,q=q,n=n,pair_lcs=values)))
else:raise ValueError(sys.argv[1])
