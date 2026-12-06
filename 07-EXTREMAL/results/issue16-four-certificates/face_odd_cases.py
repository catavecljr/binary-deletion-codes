"""Check dense local three-row profiles of prescribed lengths against recorded obstructions."""

import argparse
from collections import Counter
from functools import lru_cache
from itertools import product
import json
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'issue16-four-small'))
from q16_reduction import rank


@lru_cache(None)
def rows(f, total):
    if f == 0:
        return [()] if total == 0 else []
    return [(a, *tail) for a in range(max(1, total-4*(f-1)), min(4, total-f+1)+1)
            for tail in rows(f-1, total-a)]


def layers(cols):
    sums = [sum(c) for c in cols]
    return (sum(map(rank, cols)) <= 64 and sum(s >= 11 for s in sums) <= 3
            and all(sum(max(0, s-8-j) for s in sums) <= (4-j)**2 for j in range(4)))


def audit(args):
    sys.path.insert(0, str(args.three.resolve()))
    from q9_search import canonical, embedding, fmt, profile
    cuts = [profile(s) for s in args.cores.read_text().splitlines() if s.strip()]
    report = []
    for token in args.cases:
        f, *lengths = map(int, token.split('/'))
        assert len(lengths) == 3 and lengths == sorted(lengths)
        raw = set()
        for rr in product(*(rows(f, n) for n in lengths)):
            if tuple(sorted(rr[0])) != rr[0]:
                continue
            raw.add(canonical(tuple(sorted(zip(*rr)))))
        survived = sorted(c for c in raw if layers(c))
        cases = []
        for c in survived:
            for k in cuts:
                match = embedding(k, c)
                if match:
                    perm, cols = match
                    cases.append(dict(profile=fmt(c), core=fmt(k), rows=perm, columns=cols))
                    break
            else:
                cases.append(dict(profile=fmt(c)))
        opened = [c['profile'] for c in cases if 'core' not in c]
        report.append(dict(f=f, lengths=lengths, orbits=len(raw), layers=len(cases),
                           open=opened, certificates=cases))
        print(f, lengths, len(raw), len(cases), len(opened), *opened, sep=' | ', flush=True)
    args.output.write_text(json.dumps(report, indent=2)+'\n', encoding='ascii')


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cores',type=Path,required=True)
    p.add_argument('three', type=Path)
    p.add_argument('cases', nargs='+')
    p.add_argument('--output', type=Path, required=True)
    audit(p.parse_args())
