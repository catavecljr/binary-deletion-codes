"""Seven full-support columns up to simultaneous row and alphabet permutations."""
from itertools import combinations, combinations_with_replacement, permutations
from high_shapes import face_minimum, projections, rank


PERMS = tuple(permutations(range(4)))


EDGES = tuple(combinations(range(4),2))


NORMAL = tuple(tuple(4 if i in edge else 1 for i in range(4)) for edge in EDGES)


def orbit_lists():
    for exceptional in (None, (1,1,3,4), (1,2,4,4)):
        stabilizer = [p for p in PERMS if exceptional is None or tuple(exceptional[i] for i in p)==exceptional]
        for sequence in combinations_with_replacement(range(6),7-(exceptional is not None)):
            counts = tuple(sequence.count(i) for i in range(6))
            if any(tuple(counts[EDGES.index(tuple(sorted((p[i],p[j]))))] for i,j in EDGES) < counts for p in stabilizer):
                continue
            yield [NORMAL[i] for i in sequence]+([exceptional] if exceptional is not None else [])


def budgets(columns):
    g = sum(sum(v)-8 for v in columns)
    faces = list(zip(*(projections(v) for v in columns)))
    ranks = [sum(map(rank,p)) for p in faces]
    ell = tuple((r+3)//4 for r in ranks)
    if sum(ell) != 4+g:
        return
    emin = tuple(next((e for e in range(19) if face_minimum(e,face)<=loss), 100) for face, loss in zip(faces,ell))
    emax = tuple((7+sum(v[i] for v in columns))//4 for i in range(4))
    if sum(emin)>18 or any(a>b for a,b in zip(emin,emax)):
        return
    return ell,emin,emax,tuple(4*x-r for x,r in zip(ell,ranks))
