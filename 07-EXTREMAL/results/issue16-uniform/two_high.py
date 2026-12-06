"""Projection-cost enumeration of the surviving four-row high columns at total loss two."""
from itertools import combinations, combinations_with_replacement, permutations, product
import json
from pathlib import Path
import argparse
from defect_faces import all_bans
from faces import match


ENVELOPE = (0,4,7,10,12,14,15,16)


def repeated_weak(archive):
    known = all_bans(archive)
    types = sorted({''.join(o) for x in '1234' for o in permutations('44' + x)})
    tried = 0
    kept = []
    for rest in combinations_with_replacement(types, 4):
        if sum(sum(map(int, c)) - 8 for c in rest) != 12 or rest.count('444') > 1:
            continue
        tried += 1
        cols = ('144',)*4 + rest
        if not any(match(small, cols) for small, _ in known):
            kept.append(tuple(sum(int(c[i]) for c in cols) for i in range(3)))
    assert tried == 33 and kept == [(16,32,32)]


def local_allowed(e, a, extra):
    if min(a) < e or max(a) > 4 * e:
        return False
    g = sum(a) - 8 * e
    if g > (ENVELOPE[e] if e < len(ENVELOPE) else 16):
        return False
    if sum((4 * e - n) // 4 for n in a) < 3 - (16 - g):
        return False
    if g == 16 and e == 7 and sorted(a) != [16,28,28]:
        return False
    if g == 16 and e == 8:
        if all(n % 4 for n in a):
            return False
        for i in range(3):
            weak = tuple(1 if q == i else 4 for q in range(3))
            if extra.count(weak) >= 4 and a != tuple(16 if q == i else 32 for q in range(3)):
                return False
    return True


def local_residues(e, loss, rows):
    masks = [subset for length in range(len(rows) + 1) for subset in combinations(rows, length)]
    v = set()
    for a,b in product(range(e, 4 * e + 1), repeat=2):
        n = (a,b,8 * e + 16 - loss - a - b)
        for extra in masks:
            w = tuple(n[i] + sum(c[i] for c in extra) for i in range(3))
            if not local_allowed(e + len(extra), w, extra):
                break
        else:
            v.add(tuple(a % 4 for a in n))
    return v


def low_24(family):
    cols = family['columns']
    v = {tuple(sum(int(c[i]) for c in cols) % 4 for i in range(4))}
    for omit, (e, ell) in enumerate(zip(family['private_alphabet_min'], family['face_deficits'])):
        rows = [tuple(int(x) for i, x in enumerate(c) if i != omit) for c in cols]
        opts = local_residues(e, ell, rows)
        opts = [r[:omit] + (0,) + r[omit:] for r in opts]
        v = {tuple((a+b) % 4 for a,b in zip(u,r)) for u in v for r in opts}
    return min(sum((a-1) % 4 for a in r) for r in v) if v else None


def costs(column):
    nums = tuple(map(int, column))
    gains = sum(nums) - 8
    values = []
    for omitted in range(len(nums)):
        x, y, z = sorted(nums[:omitted] + nums[omitted + 1:])
        values.append(x * y if x + y + z > 8 else y + 2 * x - 2)
    return gains, values, sum(values) - 4 * gains


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--archive', type=Path, default=Path(__file__).resolve().parents[1]/'issue16-three/evidence/search-inputs.zip')
    args = cli.parse_args()
    repeated_weak(args.archive)
    rows = tuple(permutations(range(4)))
    choices = [(c, *costs(c)) for c in map(''.join, product('1234', repeat=4)) if costs(c)[2] <= 8]
    admissible = []
    raw = 0

    def visit(cols, start, gain, ranks, charge):
        nonlocal raw
        if cols:
            deficits = tuple((r + 3) // 4 for r in ranks)
            loss = sum(deficits) - gain
            if loss <= 2:
                assert loss == 2
                raw += 1
                rotated = (tuple(sorted(''.join(c[i] for i in p) for c in cols)) for p in rows)
                if cols == min(rotated):
                    sizes = []
                    for o, loss_t in enumerate(deficits):
                        size = next(e for e, g in enumerate(ENVELOPE) if g >= 16 - loss_t)
                        projected_gain = sum(sum(int(c[i]) for i in range(4) if i != o) - 8 for c in cols)
                        if projected_gain == loss_t:
                            size = max(size, 7 - len(cols))
                        sizes.append(size)
                    q_min = len(cols) + sum(sizes)
                    admissible.append(dict(columns=cols, ranks=ranks, face_deficits=deficits,
                                           private_alphabet_min=sizes, alphabet_min=q_min))
        for i in range(start, len(choices)):
            col, g, costs_for_faces, d = choices[i]
            if charge + d <= 8:
                visit(cols + (col,), i, gain + g, tuple(a + b for a, b in zip(ranks, costs_for_faces)), charge + d)

    visit((), 0, 0, (0, 0, 0, 0), 0)
    assert raw == 128 and len(admissible) == 15 and min(r['alphabet_min'] for r in admissible) == 24
    for family in admissible:
        if family['alphabet_min'] == 24:
            price = low_24(family)
            assert price is None or price >= 6
            family['quarter_price_24'] = price
    five = {}
    for col in product(range(1, 5), repeat=5):
        if tuple(sorted(col)) != col:
            continue
        p = []
        for x, y, z in combinations(col, 3):
            p.append(x * y if x + y + z > 8 else y + 2 * x - 2)
        g = sum(col) - 8
        if sum(p) - 4 * g <= 8:
            assert sum((v + 3) // 4 for v in p) > 2 + g
            five[''.join(map(str, col))] = sum(p) - 4 * g
    assert five == {'11134': 8, '11144': 7}
    print(json.dumps(dict(rank_charge_by_five_support=five, labeled_families=raw,
                          four_row_orbits=admissible), separators=(',', ':')))


if __name__ == '__main__':
    main()
