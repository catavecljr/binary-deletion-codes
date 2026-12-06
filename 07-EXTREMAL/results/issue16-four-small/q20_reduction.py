"""Reduce a putative four-word (q,n)=(20,55) to one three-word eight-letter input."""

from itertools import combinations_with_replacement, permutations, product
import json
from pathlib import Path
import sys
from charge_lp import column
from shifted_layers import archived


def orbit(cols):
    return min(tuple(sorted(''.join(c[r] for r in p) for c in cols))
               for p in permutations(range(3)))


def main():
    source = Path(sys.argv[1]).resolve()
    sys.path.insert(0, str(source))
    from q9_search import embedding, profile
    negatives = archived(source/'evidence', 8)

    def identify(line):
        for small, where in sorted(negatives.items(), key=lambda kv: (len(kv[0]), kv[0])):
            inject = embedding(profile(small), profile(line))
            if inject:
                return {'input': line, 'core':small, 'source':where,
                        'row_permutation':inject[0], 'column_injection':inject[1]}
        return {'input':line,'status':'open'}

    # Both inequalities use absolute capacities R<=256, H1<=36 and H2<=16.
    # The dual weights below are multiplied by eight throughout.
    tight = []
    for col in combinations_with_replacement(range(5), 4):
        _, r, _, h1, h2, _ = column(col)
        left = 8 * sum(col)
        rights = (72+r+4*h2, 70+r+2*h1+2*h2)
        assert min(rights) >= left
        if left == rights[0] == rights[1]:
            tight.append(''.join(map(str,col)))
    assert tight == ['0244','0344','0444','1244']
    print(json.dumps({'simultaneous_equality_columns':tight}))
    near = ('344','434','443')
    low = ('244','424','442','334','343','433')
    four_high = {orbit(t) for t in combinations_with_replacement(near,4)}
    for t in sorted(four_high):
        row = identify(' '.join(t))
        assert 'core' in row
        print(json.dumps(row))
    primaries = {orbit(('444',)+a+b) for a,b in product(combinations_with_replacement(near,2),
                                                        combinations_with_replacement(low,2))}
    opened = []
    for t in sorted(primaries):
        row = identify(' '.join(t))
        if 'core' not in row:
            opened.append(t)
        print(json.dumps(row))
    assert len(primaries)==26 and opened == [('244', '244', '344', '344', '444')]
    for short, expected in (((1,0,3,2),False), ((1,2,3,0),True)):
        extended = list(opened[0])
        for omitted in range(1,4):
            extended.append(''.join(str(1 if j==omitted else 2 if j==short[omitted] else 4)
                                    for j in (1,2,3)))
        row = identify(' '.join(extended))
        assert ('core' in row) == expected
        print(json.dumps({'shorts':short, **row}))


if __name__ == '__main__':
    main()
