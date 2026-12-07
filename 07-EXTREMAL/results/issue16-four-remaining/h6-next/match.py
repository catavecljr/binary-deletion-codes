"""Injective row and alphabet projections, with coordinatewise multiplicity contraction."""
from functools import lru_cache
from itertools import permutations


def columns(profile):
    return tuple(tuple(map(int, c)) for c in profile.split())


@lru_cache(None)
def orientations(small, rows):
    out = []
    seen = set()
    for p in permutations(range(rows), len(small[0])):
        oriented = []
        for c in small:
            v = [0] * rows
            for j, k in enumerate(p):
                v[k] = c[j]
            oriented.append(tuple(v))
        k = tuple(sorted(oriented))
        if k not in seen:
            seen.add(k)
            out.append((p, oriented))
    return out


class Target:
    def __init__(self, big):
        self.big = big
        self.rows = len(big[0])
        self.masks = {}

    def mask(self, col):
        if col not in self.masks:
            self.masks[col] = sum(1 << i for i, b in enumerate(self.big) if all(x <= y for x, y in zip(col, b)))
        return self.masks[col]

    def embedding(self, small):
        if len(small[0]) > self.rows or len(small) > len(self.big):
            return
        for p, cols in orientations(small, self.rows):
            masks = tuple(self.mask(c) for c in cols)
            if 0 in masks:
                continue
            order = sorted(range(len(masks)), key=lambda k: masks[k].bit_count())
            union = 0
            for n, k in enumerate(order, 1):
                union |= masks[k]
                if union.bit_count() < n:
                    break
            else:
                owner = [-1] * len(self.big)
                def extend(k):
                    nonlocal seen
                    candidates = masks[k] & ~seen
                    while candidates:
                        bit = candidates & -candidates
                        candidates -= bit
                        if bit & seen:
                            continue
                        seen |= bit
                        i = bit.bit_length() - 1
                        if owner[i] == -1 or extend(owner[i]):
                            owner[i] = k
                            return True
                    return False
                for k in order:
                    seen = 0
                    if not extend(k):
                        break
                else:
                    match = [None] * len(small)
                    for i, k in enumerate(owner):
                        if k >= 0:
                            match[k] = i
                    assert len(set(match)) == len(small)
                    assert all(c[j] <= self.big[match[i]][r] for i, c in enumerate(small) for j, r in enumerate(p))
                    return p, tuple(match)


def check_injection(small,big,rows,labels):
    assert len(rows)==len(set(rows))==len(small[0]) and all(0<=r<len(big[0]) for r in rows)
    assert len(labels)==len(set(labels))==len(small) and all(0<=k<len(big) for k in labels)
    assert all(c[j]<=big[labels[i]][r] for i,c in enumerate(small) for j,r in enumerate(rows))
