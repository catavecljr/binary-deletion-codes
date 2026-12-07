"""Enumerate the residual six-high graph orbits using their face budget residues alone."""

from collections import Counter
from itertools import combinations, combinations_with_replacement, permutations
import json


EDGES = tuple(combinations(range(4), 2))
ROW_PERMS = tuple(permutations(range(4)))
SPECIAL = tuple((e, mark) for e, pair in enumerate(EDGES) for mark in set(range(4)) - set(pair))
EDGE_MAP = tuple(tuple(EDGES.index(tuple(sorted((p[a], p[b])))) for a, b in EDGES) for p in ROW_PERMS)


def degree(edge_multiset):
    return tuple(sum(i in EDGES[e] for e in edge_multiset) for i in range(4))


def table(t):
    raw, partial, kept = set(), set(), {}
    for special in combinations_with_replacement(SPECIAL, t):
        # Fix an oriented special multiset up to simultaneous row relabeling.
        images = [tuple(sorted((ep[e], rp[m]) for e, m in special)) for rp, ep in zip(ROW_PERMS, EDGE_MAP)]
        if min(images) != special:
            continue
        stabilizer = [p for img, p in zip(images, EDGE_MAP) if img == special]
        marked_degree = degree(tuple(e for e, _ in special))
        for ordinary in combinations_with_replacement(range(6), 6-t):
            if min(tuple(sorted(p[e] for e in ordinary)) for p in stabilizer) != ordinary:
                continue
            orbit = special, ordinary
            raw.add(orbit)
            if t < 2 and max(ordinary.count(e) for e in ordinary) >= 5:
                continue
            partial.add(orbit)
            d = degree(ordinary)
            residue = tuple((-x-2*y) % 4 for x, y in zip(d, marked_degree))
            if sum(residue) <= 4-2*t:
                kept[orbit] = dict(degree=d, residue=residue)
    return raw, partial, kept


if __name__ == '__main__':
    outputs = []
    for t, sizes in enumerate([(32, 29, 17), (136, 132, 23), (448, 448, 19)]):
        raw, partial, kept = table(t)
        assert tuple(map(len, (raw, partial, kept))) == sizes
        output = dict(special=t, raw=len(raw), parallel_cut=len(partial), congruence=len(kept))
        weighted = Counter(tuple(sorted(r['residue'])) for r in kept.values())
        output['residues'] = {' '.join(map(str, key)): value for key, value in sorted(weighted.items())}
        if t == 2:
            types = Counter(len(set(EDGES[special[0][0]]) & set(EDGES[special[1][0]])) for special, _ in kept)
            assert types == {2: 7, 1: 6, 0: 6}
            output['common_endpoints_of_special_edges'] = types
        outputs.append(output)
    print(json.dumps(outputs, indent=1))
