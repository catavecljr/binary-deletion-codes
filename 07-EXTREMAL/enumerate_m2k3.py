"""List all sorted core length vectors for m=2, k=3, with witnesses.

Run `python -B enumerate_m2k3.py --e 6` for a single alphabet size.
No dependencies. stdout is JSON. All letters are integers from 0 to e-1.
"""
import argparse
import json
from itertools import combinations


def words(counts, classes=None):
    """Generate all multiset words, optionally ordering first uses within each class."""
    remaining = list(counts)
    prefix = []
    size = sum(counts)
    previous = [None] * len(counts)
    if classes is not None:
        last = {}
        for x, cls in enumerate(classes):
            previous[x] = last.get(cls)
            last[cls] = x

    def visit():
        if len(prefix) == size:
            yield tuple(prefix)
            return
        for x, count in enumerate(remaining):
            if count == 0:
                continue
            p = previous[x]
            if p is not None and count == counts[x] and remaining[p] == counts[p]:
                continue
            prefix.append(x)
            remaining[x] -= 1
            yield from visit()
            remaining[x] += 1
            prefix.pop()

    yield from visit()


def spectrum(word, e):
    """Bit id e^2*x+e*y+z means xyz occurs in increasing positions."""
    result = 0
    for x, y, z in combinations(word, 3):
        result |= 1 << ((x * e + y) * e + z)
    return result


def find_core(classes):
    e = len(classes)
    # -1: all single, 3: all doubled, i in [0,2]: single only in row i.
    counts = [
        tuple(1 + (cls != -1 and cls != i) for cls in classes)
        for i in range(3)
    ]
    catalogs = {}
    for row in (1, 2):
        spec = counts[row]
        if spec not in catalogs:
            catalogs[spec] = [(word, spectrum(word, e)) for word in words(spec)]
    second, third = (catalogs[spec] for spec in counts[1:])
    for a in words(counts[0], classes):
        mask = spectrum(a, e)
        twos = [(w, v) for w, v in second if not mask & v]
        if not twos:
            continue
        threes = twos if second is third else [(w, v) for w, v in third if not mask & v]
        for b, u in twos:
            for c, v in threes:
                if not u & v:
                    return a, b, c
    return None


def check(core, e):
    masks = []
    for word in core:
        assert set(word) == set(range(e))
        assert all(word.count(x) in (1, 2) for x in range(e))
        masks.append(spectrum(word, e))
    assert all((u & v) == 0 for u, v in combinations(masks, 2))


def vectors(core, fillers):
    """Undo reduction: keep a filler single or double it adjacently in one row."""
    t = len(fillers)
    for x in range(t + 1):
        for y in range(t - x + 1):
            for z in range(t - x - y + 1):
                extras = (fillers[:x], fillers[x:x+y], fillers[x+y:x+y+z])
                a = [tuple(v for s in w for v in (s,) * (1 + (s in add)))
                     for w, add in zip(core, extras)]
                yield tuple(sorted(a, key=lambda w: (len(w), w)))


def enumerate_e(e):
    found = {}
    tested = []
    # f is the number doubled in all three rows. d_i counts letters single
    # only in row i. Sorting the d_i costs only a permutation of rows.
    for f in range(min(1, e) + 1):
        for d0 in range(e + 1):
            for d1 in range(d0, e + 1):
                for d2 in range(d1, e + 1):
                    hard = f + d0 + d1 + d2
                    if hard > e or e + hard + f > 8:
                        continue
                    fillers = list(range(e - hard))
                    classes = [-1] * len(fillers) + [0]*d0 + [1]*d1 + [2]*d2 + [3]*f
                    core = find_core(classes)
                    tested.append({"f": f, "d": [d0, d1, d2], "core": core})
                    if core is None:
                        continue
                    check(core, e)
                    for expanded in vectors(core, fillers):
                        key = tuple(map(len, expanded))
                        if key not in found:
                            check(expanded, e)
                            found[key] = expanded
    return {"e": e, "patterns": tested,
            "vectors": [{"lengths": k, "words": v} for k, v in sorted(found.items())]}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--e", type=int, choices=range(9), required=True)
    args = parser.parse_args()
    print(json.dumps(enumerate_e(args.e), separators=(",", ":")))
