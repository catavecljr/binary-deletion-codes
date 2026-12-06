from itertools import combinations, product
import json

WORDS = ('BDDAABCC', 'ECCAAEDD', 'DBBADEE', 'CEEACBB')
TRIPLE_LABELS = ('E', 'B', 'C', 'D')  # triple excluding index 0, 1, 2, 3

def ending_ranks(x, y):
    # Independent direct test: before an endpoint either a common letter exists or it does not.
    if set(combinations(x, 3)) & set(combinations(y, 3)):
        raise ValueError('shared subsequence of length three')
    return {(i,j): 1 + int(bool(set(x[:i]) & set(y[:j])))
            for i,a in enumerate(x) for j,b in enumerate(y) if a == b}

def main():
    result = []
    ranks = {(i,j): ending_ranks(WORDS[i], WORDS[j]) for i,j in combinations(range(4),2)}
    for T in combinations(range(4),3):
        pairs = list(combinations(T,2))
        label = TRIPLE_LABELS[next(i for i in range(4) if i not in T)]
        cubes = {}
        for a in ('A',label):
            occurrences = [[i for i,b in enumerate(WORDS[v]) if a==b] for v in T]
            points = set()
            for positions in product(*occurrences):
                p = dict(zip(T,positions))
                points.add(''.join(str(ranks[i,j][p[i],p[j]]) for i,j in pairs))
            cubes[a] = sorted(points)
        assert len(cubes['A']) == (2 if 0 in T and 1 in T else 1)
        assert len(cubes[label]) == 4
        assert set(cubes[label]).isdisjoint(cubes['A'])
        free = sorted({''.join(p) for p in product('12',repeat=3)} - set(cubes[label]) - set(cubes['A']))
        result.append(dict(triple=T,points=cubes,free=free))
    print(json.dumps(dict(words=WORDS,triples=result),indent=2))

if __name__ == '__main__':
    main()
