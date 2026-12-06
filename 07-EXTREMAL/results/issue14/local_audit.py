"""Four-letter obstruction and distinct-edge windows (Python standard library)."""
from functools import cache
from itertools import permutations, product


def rank_matrices(rows, cols):
    # Two upper sets specify the cells with rank >=2 and >=3. Enumerate their
    # complements as weakly decreasing row lengths; nested boundaries enforce order.
    frontiers = [v for v in product(range(cols + 1), repeat=rows)
                 if all(x >= y for x, y in zip(v, v[1:]))]
    out = []
    for lower in frontiers:
        for upper in frontiers:
            if any(x > y for x, y in zip(lower, upper)):
                continue
            m = [[int(j >= lower[i]) + int(j >= upper[i]) for j in range(cols)] for i in range(rows)]
            if all(m[i][j] < m[i + 1][j + 1] for i in range(rows-1) for j in range(cols-1)):
                out.append(m)
    return out


def tight_tiles():
    pts = list(product(range(3), repeat=3))
    pairs = [(0,1), (0,2), (1,2)]
    pairid = {p:i for i,p in enumerate(pairs)}
    options = set()
    for f, g, h in [(3,3,1), (3,3,2), (3,3,3), (3,2,2)]:
        shape = (f,g,h)
        masks = set()
        smallest = 28
        for ab in rank_matrices(f, g):
            for ac in rank_matrices(f, h):
                # Partial bit by (j,k), aggregated for all i, excludes the BC coordinate.
                two = [[sum({1 << (9*ab[i][j] + 3*ac[i][k]) for i in range(f)})
                        for k in range(h)] for j in range(g)]
                for bc in rank_matrices_cached(g, h):
                    mask = 0
                    for j in range(g):
                        for k in range(h):
                            mask |= two[j][k] << bc[j][k]
                    size = mask.bit_count()
                    smallest = min(smallest, size)
                    if size == 3*(sum(shape)-6):
                        masks.add(mask)
        assert smallest >= 3*(sum(shape)-6)
        print(shape,'min cells',smallest,'tight masks before relabel',len(masks))
        for pi in permutations(range(3)):
            v = tuple(shape[i] % 3 for i in pi)
            coords = [pairid[tuple(sorted((pi[i],pi[j])))] for i,j in pairs]
            transform = [1 << (9*p[coords[0]]+3*p[coords[1]]+p[coords[2]]) for p in pts]
            for mask in masks:
                permuted = sum(bit for idx,bit in enumerate(transform) if (mask >> idx) & 1)
                options.add((permuted, v))
    return sorted(options)


rank_matrices_cached = cache(rank_matrices)



from collections import Counter
from itertools import combinations


def four_letter_check():
    all_tiles=tight_tiles()
    nine={m for m,v in all_tiles if m.bit_count()==9}
    six={m for m,v in all_tiles if m.bit_count()==6}
    singles=pairs=triples=0
    for f in nine:
        candidates=[m for m in six if m&f==0]
        singles+=len(candidates)
        for x,y in combinations(candidates,2):
            if x&y==0:
                pairs+=1
                triples+=int((((1<<27)-1) ^ f ^ x ^ y) in six)
    answer=(len(nine),len(six),singles,pairs,triples)
    print('nine, six, single, pair, triple-completions',answer)
    assert answer==(144,558,498,69,0)


def window_check():
    for b in (5,6,7):
        edges=list(combinations(range(b),3)); costs={}
        for size in range(5):
            for family in combinations(edges,size):
                deg=Counter(v for edge in family for v in edge)
                key=tuple(-deg[i]%3 for i in range(b))
                costs.setdefault(key,size)
        print('b',b,'minimum-edge histogram',sorted(Counter(costs.values()).items()))
        assert len(costs)==3**(b-1)


if __name__=='__main__':
    four_letter_check()
    window_check()
