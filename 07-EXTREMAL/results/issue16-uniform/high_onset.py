"""Audit group arithmetic, bounded incidence assignments, and the small-loss predicates."""
from collections import Counter
from itertools import combinations, combinations_with_replacement
import json
from math import comb

from earlier import outside_donors


def ceiling(n, d):
    return (n+d-1)//d


def quantities(k, s):
    w = (-k) % 4
    loss = 8*s - 5*k
    a = (loss - w)//4
    j = (k-8*a-3*w)//4
    t = 5*a + w + 3*j
    e = s + 6*a - t
    assert 8*a+3*w+4*j == k and 4*a+w == loss
    assert a >= 1 and k > 44*a+11*w and j > 9*a+2*w and t >= 35 and e >= 0
    assert e*2 == 30*s - 19*k - w
    return a, w, j, t, e


def sample(k, s):
    a, w, j, t, e = quantities(k, s)
    cursor = 0
    groups, edges, slots, lows, deltas, virtual = [], [], [], set(), [0]*k, {}

    def new_group(size):
        nonlocal cursor
        part = tuple(range(cursor, cursor+size))
        cursor += size
        groups.append(part)
        return part

    def split(u, v, x):
        edges.append((u, v, x, len(groups)-1))
        deltas[u] += x
        deltas[v] += 4-x

    def path_or_star(part):
        if k % 3:
            for i, x in enumerate((1, 2, 3)):
                split(part[i], part[i+1], x)
        else:
            for leaf in part[1:]:
                split(part[0], leaf, 3)

    for _ in range(a):
        octet = new_group(8)
        for capsule in (octet[:4], octet[4:]):
            for i, change in zip(capsule, (-5, -5, -8, -8)):
                deltas[i] += change
            for face, c in zip(combinations(capsule, 3), (capsule[0], capsule[1], capsule[0], capsule[1])):
                virtual[face] = c
            split(capsule[0], capsule[1], 2)
        path_or_star(octet[2:4] + octet[6:8])
    for _ in range(w):
        part = new_group(3)
        u, v, c = part
        virtual[part] = c
        for i, change in zip(part, (-1, -3, 3)):
            deltas[i] += change
        split(u, c, 2)
        if k % 3 == 0:
            lows.add(c)
    for g in range(j):
        part = new_group(4)
        path_or_star(part)
        if k % 3 == 0:
            lows.add(part[0])
            if g < (8*a+j)//3:
                lows.add(part[1])
    assert cursor == k and len(edges) == t
    assert len(lows) == (k//3 if k % 3 == 0 else 0)
    for i, delta in enumerate(deltas):
        base = 0 if k % 3 else (-8 if i in lows else 4)
        gap = 5 - base - delta
        assert 0 <= gap <= 12 and gap % 4 == 0
        slots.extend([i]*(gap//4))
    assert len(slots) == t+2*e
    assert max(sum(i in part for i in slots) for part in groups) <= 18
    reserve = []
    if e in (1, 2):
        reserve = list(dict.fromkeys(slots))[:2*e]
        for i in reserve:
            slots.remove(i)
    donors = outside_donors(edges, groups, slots)
    rest = Counter(slots) + Counter(reserve) - Counter(donors)
    assert sum(rest.values()) == 2*e and max(rest.values(), default=0) <= e
    for (u, v, x, g), c in zip(edges, donors):
        face = tuple(sorted((u, v, c)))
        assert face not in virtual and c not in groups[g]
        virtual[face] = c
    short = Counter(virtual.values())
    long = Counter(i for f, c in virtual.items() for i in f if i != c)
    assert max(short.values()) <= 4 and max(long.values()) <= 6
    d = comb(k-1, 2)
    for u in range(1,k):
        # Direct integer cut slack using the least available quota on any u vertices.
        low_quota = min(u, k-len(lows))
        quotas = low_quota*(d//3) + (u-low_quota)*ceiling(d, 3)
        assert quotas-comb(u, 3) >= min(4*u, 6*(k-u))
    return dict(k=k, s=s, octets=a, weak=w, quartets=j, splits=t, full=e)


def price(col):
    p = 0
    for x, y, z in combinations(col, 3):
        p += x*y if x+y+z > 8 else y+2*x-2
    g = sum(col)-8
    return g, p-4*g


def check_columns():
    candidates = {}
    for h in (4, 5, 6):
        light = []
        for col in combinations_with_replacement(range(1, 5), h):
            g, d = price(col)
            assert 5*g-4 <= 3*d
            if d <= 12:
                light.append((''.join(map(str, col)), g, d))
                if h == 4:
                    assert g <= d and 2*(g-1) <= d
                    if 2*(g-1) == d:
                        assert col[0] == 1 and col[-2:] == (4,4)
        candidates[h] = light
    assert not candidates[6]
    assert [s for s, _, _ in candidates[5]] == ['11114', '11124', '11133', '11134',
                                                '11144', '11224', '11234', '11244']
    possible = []
    for cs, cg, cd in candidates[5]:
        for n in range(3):
            for extra in combinations_with_replacement(candidates[4], n):
                if cd+sum(d for _, _, d in extra) <= 12 and cg+sum(g for _, g, _ in extra) >= 7:
                    possible.append([cs]+[z for z, _, _ in extra])
    assert possible == [['11144', '1144', '1144']]
    return {h: len(rows) for h, rows in candidates.items()}


def main():
    checks = 0
    for k in range(5, 2001):
        for s in range(ceiling(19*k+(-k % 4), 30), ceiling(7*k, 11)):
            quantities(k, s)
            checks += 1
    samples = [sample(k, ceiling(19*k+(-k % 4), 30))
               for k in (52, 60, 63, 71, 74, 82, 85, 93, 96, 104, 107, 112, 115, 118, 120, 123, 126)]
    exact = [(0, range(8,121,8)), (1, range(19,132,8)), (2, range(54,143,8)), (3, range(113,154,8))]
    for loss, ks in exact:
        for k in ks:
            assert (5*k+loss) % 8 == 0
            s = (5*k+loss)//8
            assert s+1 == ceiling(19*k+(-k % 4), 30)
    print(json.dumps(dict(arithmetic_cases=checks, finite_samples=samples, light_column_counts=check_columns(),
                          sharp_ks={loss: list(ks) for loss, ks in exact}, additional=[6,7])))


if __name__ == '__main__':
    main()
