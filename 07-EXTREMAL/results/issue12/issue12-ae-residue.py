"""Audit m=3 equality mod 3 by upper sets and a 27-column exact cover (stdlib)."""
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


def covered_residues():
    options=tight_tiles()
    # For each uncovered cell branch on its incident tile. Taking the rarest
    # is optional. Each call returns all length residue triples for its subboard.
    incident = [[(mask, v) for mask,v in options if (mask >> b) & 1] for b in range(27)]
    order = sorted(range(27), key=lambda b:len(incident[b]))
    @cache
    def visit(board):
        if not board:
            return {(0,0,0)}
        b = next(b for b in order if (board >> b) & 1)
        ans = set()
        for mask,v in incident[b]:
            if mask & board == mask:
                ans.update(tuple((x+y)%3 for x,y in zip(v,r)) for r in visit(board ^ mask))
        return ans
    residues = visit((1<<27)-1)
    print('tiles',len(options),'visited',visit.cache_info().currsize,'residues',sorted(residues))
    assert (1,1,1) not in residues
    assert sorted(r for r in residues if len(set(r))==1)==[(0,0,0),(2,2,2)]


if __name__ == '__main__':
    covered_residues()

