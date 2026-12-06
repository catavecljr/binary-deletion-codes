"""Compute each pair's LCS from both indices independently of generators and SAT ranks."""
from bisect import bisect_left
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path
import json
import sys


def match_chain(left, right):
    positions = defaultdict(list)
    for j, letter in enumerate(right):
        positions[letter].append(j)
    ends = []
    for letter in left:
        for j in reversed(positions[letter]):
            at = bisect_left(ends, j)
            if at == len(ends):
                ends.append(j)
            else:
                ends[at] = j
    return len(ends)


def check(row):
    words = row['words']
    assert len(words) == 4 and len({tuple(w) for w in words}) == 4
    assert all(len(w) == row['n'] and max(Counter(w).values()) <= 4 for w in words)
    assert set().union(*map(set,words)) == set(range(row['q']))
    lengths = [match_chain(a,b) for a,b in combinations(words, 2)]
    assert lengths == row['pair_lcs'] and max(lengths) <= 4
    return dict(q=row['q'], n=row['n'], pair_lcs=lengths)


if __name__ == '__main__':
    for filename in sys.argv[1:]:
        for line in Path(filename).read_text().splitlines():
            print(json.dumps(check(json.loads(line))))
