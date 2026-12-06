"""Replay f=0, d=(0,1,3) by inserting one letter at a time."""
from functools import lru_cache
from itertools import combinations


def insert(w, label, copies):
    length = len(w) + copies
    for pos in combinations(range(length), copies):
        it = iter(w)
        yield tuple(label if i in pos else next(it) for i in range(length))


@lru_cache(None)
def lines(w):
    return sum(1 << (16 * a + 4 * b + c) for a, b, c in set(combinations(w, 3)))


def extend(triples, letter, singleton):
    for triple in triples:
        rows = [[(v, lines(v)) for v in insert(w, letter, 1 + (i != singleton))]
                for i, w in enumerate(triple)]
        for a, u in rows[0]:
            for b, v in rows[1]:
                if not (u & v):
                    for c, z in rows[2]:
                        if not (z & (u | v)):
                            yield a, b, c


if __name__ == '__main__':
    triples = [((), (), ())]
    for symbol, singleton in enumerate([1, 2, 2, 2]):
        triples = list(extend(triples, symbol, singleton))
        print(f'letters={symbol + 1} valid labelled triples={len(triples)}')
    if triples:
        raise ValueError('Found a compatible triple')
