"""Reconstruct fourfold codewords from a prescribed set of split-square faces."""
import argparse
from collections import Counter, deque
from itertools import combinations
import json
from math import comb, prod


def square(x):
    up, down, grid = [], [], []
    for a in range(7):
        up += [a] * 4
        if a == 3 and x:
            up += [7] * x
    for a in reversed(range(7)):
        down += ([3] * (4 - x) + [7] * 4) if a == 3 and x else [a] * 4
    for i in range(4):
        for j in range(4):
            if i == j and x:
                grid.append(7)
            grid.append(3 + i - j)
    return up, down, grid


def weak_square():
    return tuple([a - 1 for a in row if a != 0] for row in square(3))


def assign_shorts(k, forced, quotas):
    faces = tuple(combinations(range(k), 3))
    selected = {f: a for f, a in forced.items()}
    bins = [set() for _ in range(k)]
    for f, a in forced.items():
        bins[a].add(f)
    assert all(len(b) <= n for b, n in zip(bins, quotas))
    for start in faces:
        if start in forced:
            continue
        parent = {start: None}
        entered = set()
        queue = deque([start])
        found = None
        while queue and found is None:
            face = queue.popleft()
            for vertex in face:
                if vertex in entered:
                    continue
                entered.add(vertex)
                if len(bins[vertex]) < quotas[vertex]:
                    found = face, vertex
                    break
                for old in sorted(bins[vertex]):
                    if old not in forced and old not in parent:
                        parent[old] = face
                        queue.append(old)
        if found is None:
            raise AssertionError((k, start, quotas))
        face, new = found
        while face is not None:
            old = selected.get(face)
            selected[face] = new
            bins[new].add(face)
            if old is not None:
                bins[old].remove(face)
            new, face = old, parent[face]
    assert [len(b) for b in bins] == quotas
    return selected


def path(k, s):
    d = (8 * s // k) % 4
    transfers = {}
    third = {}
    if k % 3:
        third = {i: (i + 2) % k for i in range(k)}
    else:
        third = {i: (3 * (i // 3) + 5) % k for i in range(k - 1)}
    forced = {}
    for i, c in third.items():
        j = (i + 1) % k
        f = tuple(sorted((i, j, c)))
        assert len(set(f)) == 3 and f not in forced
        forced[f] = c
        x = (-d * (k - 1 - i)) % 4
        if x:
            transfers[f] = (i, j, c, x)
    lows = set(range(2, k, 3)) if k % 3 == 0 else set()
    return forced, transfers, {}, lows, [8 * s // k] * k


def outside_donors(edges, groups, slots):
    incoming = {}

    def match(e, visited):
        g = edges[e][3]
        for j, vertex in enumerate(slots):
            if j in visited or vertex in groups[g]:
                continue
            visited.add(j)
            if j not in incoming or match(incoming[j], visited):
                incoming[j] = e
                return True
        return False

    for e in range(len(edges)):
        assert match(e, set())
    donors = [None] * len(edges)
    for j, e in incoming.items():
        donors[e] = slots[j]
    return donors


def weak_layer(k, s):
    w = 8 * s - 5 * k
    j = (k - 3 * w) // 4
    assert k == 3 * w + 4 * j and w > 0 and j >= 2 and j % 2 == 0
    groups, edges, slots = [], [], []
    weak, lows = {}, set()
    for m in range(w):
        part = tuple(range(3 * m, 3 * m + 3))
        a, b, c = part
        groups.append(part)
        edges.append((a, c, 2, m))
        weak[part] = part
        if k % 3:
            slots.extend([a, b, b])
        else:
            lows.add(c)
            slots.extend([b, c, c])
    for m in range(j):
        start = 3 * w + 4 * m
        part = tuple(range(start, start + 4))
        a, b, c, d = part
        g = len(groups)
        groups.append(part)
        if k % 3:
            edges.extend([(a, b, 1, g), (b, c, 2, g), (c, d, 3, g)])
            slots.extend([a, d])
        else:
            lows.add(a)
            edges.extend([(v, a, 1, g) for v in [b, c, d]])
            slots.append(a)
            if m < j // 3:
                lows.add(b)
                slots.extend([b] * 3)
    excess = s - len(edges)
    assert excess >= 0 and len(slots) == len(edges) + 2 * excess
    if excess in (1, 2):
        reserve = sorted(set(slots))[:2 * excess]
        assert len(reserve) == 2 * excess
        for v in reserve:
            slots.remove(v)
    donors = outside_donors(edges, groups, slots)
    forced = {face: order[2] for face, order in weak.items()}
    transfers = {}
    for (a, b, x, _), c in zip(edges, donors):
        face = tuple(sorted((a, b, c)))
        assert len(set(face)) == 3 and face not in forced
        transfers[face] = (a, b, c, x)
        forced[face] = c
    return forced, transfers, weak, lows, [5] * k


def fifth_layer(k, s):
    a, b = 6 * k - 8 * s, 8 * s - 5 * k
    targets = [0] * k
    groups = []
    index = 0
    for size, amount in ((4, a // 4), (3, k % 2), (2, b // 2)):
        for _ in range(amount):
            part = list(range(index, index + size))
            index += size
            groups.append(part)
            for i, n in zip(part, {4: (5, 5, 5, 5), 3: (5, 5, 6), 2: (6, 6)}[size]):
                targets[i] = n
    assert index == k and sum(targets) == 8 * s
    edges = []
    heavy = set()
    for g, part in enumerate(groups):
        if len(part) >= 3:
            heavy.update(part[1:-1])
        for j, (i, z) in enumerate(zip(part, part[1:])):
            edges.append((i, z, j + 1 if len(part) >= 3 else 2, g))
    if k % 3 == 0:
        lows = set(heavy)
        pairs = [part for part in groups if len(part) == 2]
        lows.update(part[0] for part in pairs[:k // 3 - len(heavy)])
        assert len(lows) == k // 3
        slots = [v for v in sorted(lows) for _ in range(2 if v in heavy else 3)]
    else:
        lows = set()
        slots = sorted(set(range(k)) - heavy)
    if (k, s) == (6, 4):
        lows = {0, 4}
        edges = [(v, 0, 1, 0) for v in (1, 2, 3)] + [(4, 5, 2, 1)]
        donors = [4, 4, 4, 0]
    elif (k, s) == (9, 6):
        donors = [2, 5, 5, 1, 2, 1]
    else:
        donors = outside_donors(edges, groups, slots)
    forced, transfers = {}, {}
    for (i, j, x, _), c in zip(edges, donors):
        f = tuple(sorted((i, j, c)))
        assert len(set(f)) == 3 and f not in forced
        forced[f] = c
        transfers[f] = (i, j, c, x)
    return forced, transfers, {}, lows, targets


def recipe(k, s):
    if 3 * s < 2 * k:
        return weak_layer(k, s)
    return fifth_layer(k, s) if 8 * s // k == 5 else path(k, s)


def demands(k, s, transfers, weak, lows, targets):
    D = comb(k - 1, 2)
    mu = 24 * D
    quotas = [(D + 2) // 3 if i in lows else D // 3 for i in range(k)]
    assert sum(quotas) == comb(k, 3)
    core = [28 * D - 12 * b for b in quotas]
    for a, b, c in weak.values():
        core[a] -= 1
        core[b] -= 3
        core[c] += 3
    for i, j, c, x in transfers.values():
        core[i] += x
        core[j] += 4 - x
        core[c] += 4
    n, r = divmod(8 * s, k)
    n += mu
    if 8 * s // k == 5:
        expected = [mu + v for v in targets]
    else:
        expected = [n + r] + [n] * (k - 1)
    assert all(a <= u and (u - a) % 4 == 0 for u, a in zip(expected, core))
    degrees = [max(0, (n - a + 3) // 4) for a in core]
    spare = s - len(transfers)
    assert sum(degrees) <= 2 * spare and max(degrees) <= spare
    return n, quotas, core, degrees, spare


def padding(degrees, spare):
    degrees = degrees.copy()
    to_add = 2 * spare - sum(degrees)
    for i, d in enumerate(degrees):
        add = min(to_add, spare - d)
        degrees[i] += add
        to_add -= add
    assert to_add == 0
    ends = [i for i, d in enumerate(degrees) for _ in range(d)]
    edges = list(zip(ends[:spare], ends[spare:]))
    assert len(edges) == spare and all(i < j for i, j in edges)
    return edges


def words(k, s):
    forced, transfers, weak, lows, targets = recipe(k, s)
    n, quotas, cores, degrees, spare = demands(k, s, transfers, weak, lows, targets)
    selected = assign_shorts(k, forced, quotas)
    rows = [[] for _ in range(k)]
    next_letter = 0
    for face, c in selected.items():
        cost = 7
        if face in weak:
            i, j, _ = weak[face]
            blocks = weak_square()
        elif face in transfers:
            i, j, _, x = transfers[face]
            cost += 1
            blocks = square(x)
        else:
            i, j = (a for a in face if a != c)
            blocks = square(0)
        for a, block in zip((i, j, c), blocks):
            key = prod(a - v for v in face if v != a)
            rows[a].append((key, face, [next_letter + v for v in block]))
        next_letter += cost
    actual = [[v for _, _, block in sorted(pieces) for v in block] for pieces in rows]
    assert [len(row) for row in actual] == cores
    for i, j in padding(degrees, spare):
        actual[i][:0] = [next_letter] * 4
        actual[j].extend([next_letter] * 4)
        next_letter += 1
    assert next_letter == 7 * comb(k, 3) + s
    return [row[:n] for row in actual]


def lcs(a, b):
    masks = {}
    for i, ch in enumerate(b):
        masks[ch] = masks.get(ch, 0) | (1 << i)
    state = 0
    for ch in a:
        union = masks.get(ch, 0) | state
        state = union & ~(union - (2 * state + 1))
    return state.bit_count()


def verify(k, s):
    actual = words(k, s)
    q = 7 * comb(k, 3) + s
    n = (8 * q + 16 * comb(k, 3)) // k
    assert all(len(row) == n and max(Counter(row).values()) <= 4 for row in actual)
    assert all(0 <= v < q for row in actual for v in row)
    values = [lcs(a, b) for a, b in combinations(actual, 2)]
    assert max(values) <= 4
    return dict(k=k, q=q, excess_alphabet=s, n=n, pair_lcs=sorted(set(values)))


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--case', type=int, nargs=2, metavar=('K', 'S'))
    args = cli.parse_args()
    if args.case:
        print(json.dumps(verify(*args.case)))
        return
    arithmetic = total = 0
    examples = []
    for k in range(5, 51):
        start = (7 * k + 10) // 11
        for s in range(start, start + k):
            _, transfers, weak, lows, targets = recipe(k, s)
            demands(k, s, transfers, weak, lows, targets)
            arithmetic += 1
            if k <= 10 or (k in (11, 14) and s == start):
                result = verify(k, s)
                total += 1
                if s == start:
                    examples.append(result)
    print(json.dumps(dict(arithmetic=arithmetic, real_codes=total, onset_examples=examples)))


if __name__ == '__main__':
    main()
