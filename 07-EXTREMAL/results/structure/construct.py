"""Explicit constructions. Symbols and vertices are zero based. Constants implicit."""
from collections import Counter
from itertools import combinations
from math import comb
import argparse
import json


def square(m, e, column=False):
    # Select the e longest diagonals. The labels follow signed difference order.
    ds = sorted(sorted(range(1-m, m), key=lambda x: (abs(x), x))[:e])
    cells = sorted(((i, j) for i in range(m) for j in range(m) if i-j in ds),
                   key=lambda p: p[::-1] if column else p)
    w = [ds.index(i-j) for i, j in cells]
    a = [x for x in range(len(ds)) for _ in range(m)]
    return [a, a[::-1], w]


def short_roles(k):
    # Develop each full cyclic orbit. The shorter orbit consists of disjoint triples.
    def shift(T, j):
        return tuple(sorted((i+j) % k for i in T))
    role = {}
    for T in combinations(range(k), 3):
        if T in role:
            continue
        for j in range(k):
            role.setdefault(shift(T, j), (T[0]+j) % k)
    assert max(Counter(role.values()).get(i, 0) for i in range(k)) - min(
        Counter(role.values()).get(i, 0) for i in range(k)) <= 1
    return role


def glue(k, modules):
    parts = [[] for _ in range(k)]
    e = 0
    for T, pieces in modules:
        abc = sorted(set(x for w in pieces for x in w))
        rename = {x: e+j for j, x in enumerate(abc)}
        e += len(abc)
        for i, w in zip(T, pieces, strict=True):
            j, l = sorted(set(T)-{i})
            parts[i].append(((i-j)*(i-l), T, [rename[x] for x in w]))
    return [[x for _, _, w in sorted(row) for x in w] for row in parts], e


def pad(words, e, m, q, n):
    s = q-e
    d = [max(0, (n-len(w)+m-1)//m) for w in words]
    if s < 0 or max(d) > s or sum(d) > 2*s or n <= m:
        raise ValueError("This seed does not certify the requested parameters")
    spare = 2*s-sum(d)
    for i in range(len(words)):
        add = min(spare, s-d[i])
        d[i] += add
        spare -= add
    ends = [i for i, count in enumerate(d) for _ in range(count)]
    pre, post = ([[] for w in words] for _ in range(2))
    for x, (i, j) in enumerate(zip(ends[:s], ends[s:], strict=True), e):
        assert i < j
        pre[i].extend([x]*m)
        post[j].extend([x]*m)
    out = [(p+w+r[::-1])[:n] for p, w, r in zip(pre, words, post)]
    assert all(len(w) == n for w in out)
    return dict(m=m, k=len(words), q=q, n=n, core_letters=e,
                core_lengths=list(map(len, words)), extra_words=out)


def exact2(k, q):
    assert k >= 3 and q >= k
    n = (4*q+4*comb(k, 3))//k
    if k == 3:
        w = [[list(map(int, s)) for s in row] for row in
             [('12100','20211','01022'), ('00','00','00'), ('0120','110022','220011')]][q % 3]
        return pad(w, [3, 1, 3][q % 3], 2, q, n)
    roles = short_roles(k)
    switches = {}
    if n % 2:
        for i in range(0, k-1, 2):
            z = (i+2) % (k//2*2)
            switches[tuple(sorted((i, i+1, z)))] = z
    assert len(switches) == (k//2 if n % 2 else 0)
    def modules():
        for T, v in roles.items():
            if T in switches:
                z = switches[T]
                row = ['002311','1120332','3221300']
            else:
                z = v
                row = ['0120','110022','220011']
            yield (z, *sorted(set(T)-{z})), [list(map(int, w)) for w in row]
    w, e = glue(k, modules())
    return pad(w, e, 2, q, n)


def grid(m, k, q, column=False):
    assert m >= 1 and k >= 3 and q >= k
    role = short_roles(k)
    modules = [((*sorted(set(T)-{v}), v), square(m, 2*m-1, column))
               for T, v in role.items()]
    words, e = glue(k, modules)
    n = m*((2*q+m*comb(k, 3))//k)
    return pad(words, e, m, q, n)


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('mode', choices=['exact2', 'grid'])
    p.add_argument('k', type=int)
    p.add_argument('q', type=int)
    p.add_argument('--m', type=int, default=3, help='grid only')
    p.add_argument('--column', action='store_true', help='grid reading order')
    a = p.parse_args()
    print(json.dumps(exact2(a.k, a.q) if a.mode == 'exact2' else grid(a.m, a.k, a.q, a.column)))

