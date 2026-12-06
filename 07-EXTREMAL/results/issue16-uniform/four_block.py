"""Rebuild the support-four blocks, their interpolated gap, and the six-row endpoint."""
from bisect import bisect_left
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
import json
from math import prod


WORDS_25 = (
    '777788889999AAAABBBBCCCCGFHGEDFEIHG3210IFHG456345213243',
    '666655554444333322221111A9B8CA9LKJ0BC78AB9AMNLOKJMNLKML',
    'OOOONNNNMMMMLLLLKKKKJJJJ0000111122223333444455556666IIIIHHHHGGGGFFFFEEEEDDDD',
    'DDDDEEEEFFFFGGGGHHHHIIII0000JJJJKKKKLLLLMMMMNNNNOOOOCCCCBBBBAAAA999988887777',
)
WORDS_17 = (
    '5555666677778888BA9CBA9210CBA3210CB4321432',
    '44443333222211117658765ED0876FED087GFEDGFE',
    'GGGGFFFFEEEEDDDD00001111222233334444CCCCBBBBAAAA9999',
    '9999AAAABBBBCCCC0000DDDDEEEEFFFFGGGG8888777766665555',
)
FOUR_VERTICES = ((0, 0), (1, 8), (13, 44), (17, 52), (21, 58), (25, 62), (28, 64))
PRIVATE_VERTICES = ((0, 0), (4, 16), (12, 40), (20, 56), (28, 64))


def lcs_lis(first, second):
    """An increasing sequence of matched second positions gives a common subsequence."""
    positions = defaultdict(list)
    for j, letter in enumerate(second):
        positions[letter].append(j)
    tails = []
    for letter in first:
        # Descending order requires any strict LIS to use each first position at most once.
        for j in reversed(positions[letter]):
            length = bisect_left(tails, j)
            if length == len(tails):
                tails.append(j)
            else:
                tails[length] = j
    return len(tails)


def inspect(words, q, lengths, gain):
    counters = list(map(Counter, words))
    alphabet = sorted(set().union(*counters))
    assert len(alphabet) == q and list(map(len, words)) == lengths
    assert all(max(row.values(), default=0) <= 4 for row in counters)
    pair_lcs = [lcs_lis(a, b) for a, b in combinations(words, 2)]
    assert all(value <= 4 for value in pair_lcs)
    assert sum(lengths) - 8 * q == gain
    columns = {c: [row[c] for row in counters] for c in alphabet}
    return columns, dict(q=q, lengths=lengths, net=gain, all_pair_lcs=pair_lcs, words=[list(w) for w in words])


def parent_and_deletion(words, q, lengths, gain, shared, deleted, child_lengths, child_gain):
    columns, parent = inspect(words, q, lengths, gain)
    assert columns['0'] == shared
    assert all(sum(x > 0 for x in f) == 3 for c, f in columns.items() if c != '0')
    assert sorted(next(i for i, n in enumerate(columns[c]) if n == 0) for c in deleted) == list(range(4))
    child_words = [''.join(c for c in word if c not in deleted) for word in words]
    _, child = inspect(child_words, q - len(deleted), child_lengths, child_gain)
    parent['shared_column'] = shared
    child['removed_from_parent'] = list(deleted)
    return parent, child


def linear(vertices, x):
    for (a, y), (b, z) in zip(vertices, vertices[1:]):
        if a <= x <= b:
            return y + Fraction((z - y) * (x - a), b - a)
    raise ValueError(x)


def square(x):
    ascending, descending, grid = [], [], []
    for a in range(7):
        ascending.extend([a] * 4)
        if a == 3 and x:
            ascending.extend([7] * x)
    for a in reversed(range(7)):
        if a == 3 and x:
            descending.extend([3] * (4 - x) + [7] * 4)
        else:
            descending.extend([a] * 4)
    for i in range(4):
        for j in range(4):
            if i == j and x:
                grid.append(7)
            grid.append(3 + i - j)
    return ascending, descending, grid


def add_square(parts, face, roles, x, offset):
    for i, word in zip(roles, square(x)):
        key = prod(i - j for j in face if j != i)
        parts[i].append((key, face, [offset + c for c in word]))
    return offset + 7 + bool(x)


def join(parts):
    return [[c for _, _, piece in sorted(row) for c in piece] for row in parts]


def ordinary_four():
    parts = [[] for _ in range(4)]
    offset = 0
    for face in combinations(range(4), 3):
        offset = add_square(parts, face, face, 0, offset)
    rows = join(parts)
    _, result = inspect(rows, offset, list(map(len, rows)), 64)
    return result


def six_endpoint():
    parts = [[] for _ in range(6)]
    quartet = tuple(range(4))
    for i, word in enumerate(WORDS_25):
        parts[i].append((0, quartet, [int(c, 36) for c in word]))
    # Each split stores its two long endpoints, short endpoint and central split size.
    splits = [(0, 1, 4, 2), (2, 4, 5, 1), (4, 5, 3, 2), (5, 3, 2, 3)]
    prescribed = {tuple(sorted((a, b, c))): (a, b, c, x) for a, b, c, x in splits}
    short = {'015': 0, '024': 2, '025': 2, '034': 3, '035': 3, '045': 4,
             '124': 1, '125': 5, '134': 4, '135': 5, '145': 5, '234': 4}
    offset = 25
    for face in combinations(range(6), 3):
        if face[-1] < 4:
            continue
        if face in prescribed:
            a, b, c, x = prescribed[face]
        else:
            c = short[''.join(map(str, face))]
            a, b = (v for v in face if v != c)
            x = 0
        offset = add_square(parts, face, (a, b, c), x, offset)
    rows = join(parts)
    _, result = inspect(rows, 141, [241] * 6, 318)
    assert offset == 141 and result['all_pair_lcs'] == [4] * 15
    return result


def main():
    blocks = []
    _, empty = inspect([''] * 4, 0, [0] * 4, 0)
    _, common = inspect(['0000'] * 4, 1, [4] * 4, 8)
    blocks.extend((empty, common))
    blocks.extend(parent_and_deletion(WORDS_17, 17, [42, 42, 52, 52], 52, [2, 2, 4, 4],
                                      '459G', [34, 34, 40, 40], 44))
    blocks.extend(parent_and_deletion(WORDS_25, 25, [55, 55, 76, 76], 62, [1, 1, 4, 4],
                                      '67DO', [49, 49, 64, 64], 58))
    blocks.append(ordinary_four())
    assert sorted((b['q'], b['net']) for b in blocks) == list(FOUR_VERTICES)
    points = sorted(set(x for x, _ in FOUR_VERTICES + PRIVATE_VERTICES))
    gaps = [(x, linear(FOUR_VERTICES, x) - linear(PRIVATE_VERTICES, x)) for x in points]
    assert gaps[0][1] == gaps[-1][1] == 0 and all(d > 0 for _, d in gaps[1:-1])
    print(json.dumps(dict(blocks=sorted(blocks, key=lambda b: b['q']),
                          raw_polygon_gap={x: str(d) for x, d in gaps}, six=six_endpoint())))


if __name__ == '__main__':
    main()
