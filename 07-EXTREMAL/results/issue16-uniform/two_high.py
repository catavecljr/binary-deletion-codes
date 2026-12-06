"""Projection-cost enumeration of the surviving four-row high columns at total loss two."""
from itertools import combinations, permutations, product
import json


def costs(column):
    nums = tuple(map(int, column))
    gains = sum(nums) - 8
    values = []
    for omitted in range(len(nums)):
        x, y, z = sorted(nums[:omitted] + nums[omitted + 1:])
        values.append(x * y if x + y + z > 8 else y + 2 * x - 2)
    return gains, values, sum(values) - 4 * gains


def main():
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
                    admissible.append(dict(columns=cols, ranks=ranks, face_deficits=deficits))
        for i in range(start, len(choices)):
            col, g, costs_for_faces, d = choices[i]
            if charge + d <= 8:
                visit(cols + (col,), i, gain + g, tuple(a + b for a, b in zip(ranks, costs_for_faces)), charge + d)

    visit((), 0, 0, (0, 0, 0, 0), 0)
    assert raw == 128 and len(admissible) == 15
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
