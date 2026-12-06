"""Generate complete quartic-interpolation examples and recheck all pairs from saved rows."""
from collections import Counter
import gzip
from itertools import combinations
import json
from math import comb
from pathlib import Path
import sys

from left_diagonal import build
from overlap import construct
from parity_words import common


def main(mode, dest):
    runs = [("overlap", k, 3*k//2, 13) for k in (10, 12, 14, 16, 18)]
    runs.extend(("left", k, k//(14 if k%3==0 else 16), 1) for k in (15, 16, 17, 18, 21))
    dest.mkdir(exist_ok=True, parents=True)
    total = Counter()
    for kind, k, t, loss in runs:
        path = dest/f"{kind}-{k}.jsonl.gz"
        n = 24*comb(k-1, 2)-loss
        q = 7*comb(k, 3)-t
        if mode == "generate":
            data = construct(k, path) if kind == "overlap" else build(k, t, True, path)
            assert (data["k"], data["q"], data["n"]) == (k, q, n)
        elif mode == "verify":
            with gzip.open(path,"rt") as rows:
                words = [json.loads(line) for line in rows]
            assert len(words) == k and all(len(w)==n and max(Counter(w).values())<=4 for w in words)
            alphabets = list(map(set, words))
            assert all(0<=x<q for x in set().union(*alphabets))
            lcs = Counter(common(words[i],words[j],alphabets[i]&alphabets[j]) for i,j in combinations(range(k),2))
            assert lcs == {4:comb(k,2)}
            total[kind] += sum(lcs.values())
            print(json.dumps(dict(k=k, q=q, n=n, lcs=lcs)))
        else:
            raise ValueError(mode)
    if mode == "verify":
        assert total == {"left":724, "overlap":475}
        print(json.dumps(total))


if __name__ == "__main__":
    main(sys.argv[1],Path(sys.argv[2]))
