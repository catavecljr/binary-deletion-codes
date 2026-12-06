"""Read complete large-alphabet codes and independently compute every pair's LCS by bit parallelism."""
from collections import Counter
import gzip
from itertools import combinations
import json
from math import comb
from pathlib import Path
import sys


def common(left,right,shared):
    masks={}
    j=0
    for c in right:
        if c in shared:
            masks[c]=masks.get(c,0)|(1<<j)
            j+=1
    frontier=0
    for c in left:
        if c in shared:
            x=frontier|masks[c]
            frontier=x&~(x-((frontier<<1)|1))
    return frontier.bit_count()


if __name__=='__main__':
    root=Path(sys.argv[1])
    for k in (30,41):
        with gzip.open(root/f'k-{k}.jsonl.gz','rt') as f:
            words=[json.loads(line) for line in f]
        q=7*comb(k,3)+(19*k+29)//30
        n=(8*q+16*comb(k,3))//k
        assert len(words)==k and all(len(w)==n and max(Counter(w).values())<=4 for w in words)
        alphabets=list(map(set,words))
        assert set().union(*alphabets)==set(range(q))
        pairs=Counter(common(words[i],words[j],alphabets[i]&alphabets[j]) for i,j in combinations(range(k),2))
        assert pairs=={4:comb(k,2)}
        print(json.dumps(dict(q=q,k=k,n=n,lcs_histogram=pairs)))
