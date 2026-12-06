"""Explore rational supporting bounds for four-row column multiplicities."""

import argparse
from fractions import Fraction
from itertools import combinations, combinations_with_replacement
import json
from math import ceil


def rank(col):
    a, b, c = sorted(col)
    if a == 0:
        return 0
    return a*b if a+b+c>8 else max(b+2*a-2, ceil(a*b*c/4))


def column(col):
    tri = list(combinations(col, 3))
    return [1, sum(rank(p) for p in tri)] + [sum(max(0,sum(p)-8-j) for p in tri)
                                               for j in (0, 1, 2, 3)]


def main():
    import numpy as np
    from scipy.optimize import linprog
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--lo', type=int, default=2)
    parser.add_argument('--hi', type=int, default=28)
    args = parser.parse_args()
    cols = list(combinations_with_replacement(range(5), 4))
    costs = [column(c) for c in cols]
    for q in range(args.lo, args.hi+1):
        caps = [q, 256, 64, 36, 16, 4]
        r = linprog([-sum(c) for c in cols], A_ub=np.array(costs).T, b_ub=caps)
        assert r.success
        dual = [Fraction(float(-d)).limit_denominator(10**6) for d in r.ineqlin.marginals]
        assert min(dual)>=0 and all(sum(a*b for a,b in zip(c,dual))>=sum(w)
                                    for c,w in zip(costs,cols))
        bound = sum(x*y for x,y in zip(dual,caps))
        print(json.dumps({'q':q,'upper':int(bound//4),'total_rational':str(bound),'dual':list(map(str,dual))}))


if __name__ == '__main__':
    main()
