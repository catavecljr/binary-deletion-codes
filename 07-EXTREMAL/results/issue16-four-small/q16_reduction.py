"""Audit the dual equalities and all residual orbits for q=16, n=46."""

import argparse
from collections import Counter
from itertools import combinations, combinations_with_replacement, permutations, product
import json
from pathlib import Path


def rank(p):
    a, b, c = sorted(p)
    if a == 0:
        return 0
    if a + b + c > 8:
        return a * b
    return max(b + 2*a - 2, (a*b*c + 3)//4)


def charges(c):
    faces = list(combinations(c, 3))
    return (sum(map(rank, faces)),
            *(sum(max(0, sum(p)-8-j) for p in faces) for j in range(4)))


def orbit(cols):
    return min(tuple(sorted(''.join(c[i] for i in p) for c in cols))
               for p in permutations(range(3)))


def audit(args):
    column_rows = []
    tight = []
    for c in combinations_with_replacement(range(5), 4):
        name = ''.join(map(str, c))
        r, h0, h1, h2, h3 = charges(c)
        slack = [72+r+4*h2-8*sum(c), 96+r+2*h2+4*h3-10*sum(c)]
        assert min(slack) >= 0
        if slack == [0, 0]:
            tight.append(name)
        column_rows.append(dict(column=name, rank=r, layers=[h0, h1, h2, h3], slack=slack))
    assert len(column_rows) == 70 and tight == ['0344','0444','2244']
    assert 8*4*46 == 72*16 + 256 + 4*16
    assert 10*4*46 == 96*16 + 256 + 2*16 + 4*4
    counts = [v for v in product(range(17), repeat=3) if sum(v)==16 and
              all(sum(a*charges(tuple(map(int,c)))[i] for a,c in zip(v,tight))==t
                  for i,t in ((0,256),(3,16),(4,4)))]
    assert counts == [(8,4,4)]
    assert sum(a*charges(tuple(map(int,c)))[2] for a,c in zip(counts[0], tight))==36

    # Independently regenerate the complete primary-orbit list and verify each
    # cited old embedding by substituting the row permutation and column indices.
    near = ('344','434','443')
    low = ('244','424','442')
    expected = {orbit(('444',)+a+b) for a,b in product(combinations_with_replacement(near,2),
                                                        combinations_with_replacement(low,2))}
    ledger = {tuple(row['input'].split()):row for row in
              (json.loads(line) for line in args.primary_ledger.read_text().splitlines())
              if 'input' in row and len(row['input'].split())==5}
    open_cases = []
    for key in sorted(expected):
        row = ledger[key]
        if 'core' not in row:
            open_cases.append(key)
            continue
        core = tuple(tuple(map(int,c)) for c in row['core'].split())
        p, injection = row['row_permutation'], row['column_injection']
        assert sorted(p)==[0,1,2] and len(injection)==len(core)==len(set(injection))
        assert all(0<=j<len(key) for j in injection)
        assert all(col[i] <= int(key[j][p[i]]) for col,j in zip(core,injection) for i in range(3))
    assert len(expected)==8 and open_cases == [('244','244','344','344','444')]

    # Enumerate the 4-edge multigraph on the 4 row indices under the forced
    # local condition that the multiset of neighbors has one repeated point.
    graphs = []
    for edges in combinations_with_replacement(combinations(range(4),2),4):
        neighbors = [Counter(v for e in edges if d in e for v in e if d!=v) for d in range(4)]
        if any(len(n)!=1 or sum(n.values())!=2 for n in neighbors):
            continue
        graphs.append(edges)
    template = ('244','244','344','344','444','422','422')
    assert sum(rank(tuple(map(int,c))) for c in template)==64
    actual = set()
    for edges in graphs:
        for d in range(4):
            rows = tuple(i for i in range(4) if i!=d)
            s = next(v for e in edges if d in e for v in e if v!=d)
            medium = ''.join('3' if i==s else '4' for i in rows)
            projected = [''.join('2' if i in e else '4' for i in rows) for e in edges]
            actual.add(orbit(['444', medium, medium, *projected]))
    assert len(graphs)==3 and actual=={orbit(template)}
    return dict(q=16, excluded_length_if_query_unsat=46, dual_columns=column_rows,
                tight=tight, multiplicities=counts[0], face_primary_orbits=len(expected),
                face_primary_exclusions=[ledger[k] for k in sorted(expected) if 'core' in ledger[k]],
                face_primary_remaining=open_cases[0], doubled_matchings=graphs,
                word_query=' '.join(template), query_rank=64)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('primary_ledger',type=Path,help='q20-reduction.jsonl with previously certified primary embeddings')
    args=parser.parse_args()
    print(json.dumps(audit(args),indent=2))
