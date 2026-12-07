"""Exhaust the integer high-column multisets and deficit partitions at k=127."""
from collections import Counter
from itertools import combinations_with_replacement
from math import comb
import argparse
import json
from pathlib import Path

from odd_unit_three import TYPES, options, partitions_with_shapes


INFO = {s: options(s) for s in TYPES}
K = 127
S = 80
LOSS = 8*S-5*K
DELTA = 27*S-17*K


def cases():
    for size in range(1, 2*LOSS+1):
        for profile in combinations_with_replacement(TYPES, size):
            gap = 4*LOSS-sum(INFO[t][0] for t in profile)
            quarters = 4*DELTA-2*gap-sum(INFO[t][1] for t in profile)
            if not 0<=gap<=2 or quarters not in (0,4):
                continue
            loads = [INFO[t][2] for t in profile]
            shapes = partitions_with_shapes(loads,gap)
            entries = Counter(profile)
            yield dict(types=dict(entries),gap=gap,spare=quarters//4,shapes=shapes)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path)
    args=parser.parse_args()
    profiles=list(cases())
    if args.out:
        args.out.write_text(''.join(json.dumps(r)+'\n' for r in profiles),encoding='utf8')
    print(json.dumps(dict(k=K,s=S,C=comb(K,3),q=7*comb(K,3)+S,
                          target=24*comb(K-1,2)+5,L=LOSS,delta=DELTA,
                          arithmetic=len(profiles),nonempty=sum(bool(r['shapes']) for r in profiles),
                          partitions=sum(len(r['shapes']) for r in profiles),
                          by_budget=sorted((list(k),v) for k,v in Counter((r['gap'],r['spare']) for r in profiles if r['shapes']).items()))))


if __name__=='__main__':
    main()
