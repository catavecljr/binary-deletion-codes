"""Bounded order-SAT search. Only verified word witnesses establish a lower bound."""
from itertools import combinations, combinations_with_replacement, permutations, product
import json
from pathlib import Path
import sys

from pysat.solvers import Minisat22


def profiles():
    types = sorted({p for t in ((3,3,3), (3,3,2), (3,3,1), (3,2,2))
                    for p in permutations(t)})
    # The equality-cover audit leaves precisely these two multiplicity profiles
    # up to simultaneous renaming and permuting the three words.
    yield 113, [(3,3,2)] + [(3,3,1)]*3 + [(3,1,3)]*2 + [(1,3,3)]*2
    yield 113, [(1,3,3)]*5 + [(3,1,3)]*2 + [(3,3,1)]*2
    for e in range(3, 7):
        for prof in combinations_with_replacement(types, e):
            lens = list(map(sum, zip(*prof)))
            delta = sum(lens) - 6*e
            if sum(t == (3,3,3) for t in prof) > 1 or not 6 <= delta <= 9:
                continue
            if delta - sum((l - 112) % 3 for l in lens) < 6:
                continue
            if any(tuple(sorted(tuple(t[i] for i in perm) for t in prof)) < prof
                   for perm in permutations(range(3))):
                continue
            yield 112, list(prof)


def search(n, profile, budget):
    seq = [[(a, j) for a,t in enumerate(profile) for j in range(t[w])] for w in range(3)]
    counter = 1  # literal 1 represents true
    clauses = [[1]]

    def fresh():
        nonlocal counter
        counter += 1
        return counter

    def add(*lits):
        if 1 not in lits:
            clauses.append([x for x in lits if x != -1])

    before = [{} for _ in seq]
    for w, events in enumerate(seq):
        rel = before[w]
        for x in events:
            rel[x,x] = -1
        for x,y in combinations(events, 2):
            lit = 1 if x[0] == y[0] else fresh()
            rel[x,y], rel[y,x] = lit,-lit
            if w == 0 and x[1] == y[1] == 0 and profile[x[0]] == profile[y[0]]:
                add(lit)
        for x,y,z in combinations(events, 3):
            a,b,c = rel[x,y],rel[y,z],rel[z,x]
            add(-a,-b,-c)
            add(a,b,c)
    for i,j in combinations(range(3), 2):
        matches = [(x,y) for x,y in product(seq[i],seq[j]) if x[0] == y[0]]
        ranks = {p:(fresh(),fresh()) for p in matches}
        for p in matches:
            x,y = p
            r2,r3 = ranks[p]
            add(-r3,r2)
            lower = min(x[1],y[1]) + 1
            upper = 3 - min(profile[x[0]][i]-x[1]-1,profile[y[0]][j]-y[1]-1)
            for lev,var in ((2,r2),(3,r3)):
                if lower >= lev:
                    add(var)
                if upper < lev:
                    add(-var)
            for q in matches:
                u,v = q
                if x == u or y == v:
                    continue
                # If p is strictly southwest of q, rank(q) >= rank(p)+1.
                neg = (-before[i][x,u],-before[j][y,v])
                add(*neg,ranks[q][0])
                add(*neg,-r2,ranks[q][1])
                add(*neg,-r3)
    with Minisat22(bootstrap_with=clauses) as solver:
        solver.conf_budget(budget)
        decision = solver.solve_limited()
        if decision is not True:
            return {"status":"budget" if decision is None else "solver-unsat"}
        truth = set(solver.get_model())
    words = []
    for w,row in enumerate(seq):
        rank = lambda t: sum(before[w][p,t] in truth for p in row)
        words.append([a for a,_ in sorted(row,key=rank)])
    spectra = [set(combinations(w,4)) for w in words]
    if any(s & t for s,t in combinations(spectra,2)):
        raise ValueError("invalid SAT witness")
    e = len(profile)
    demands = [max(0,(n-len(w)+2)//3) for w in words]
    if max(demands) > 55-e or sum(demands)>2*(55-e):
        raise ValueError("degree test failed")
    return {"status":"witness","words":words,"demands":demands}


if __name__ == "__main__":
    # Preserve all tried profiles, including budget exhaustion. Boundaries on
    # the number of profiles and conflicts apply only to this exploratory scan.
    reached = set()
    for i,(n,profile) in enumerate(profiles()):
        if i >= 180:
            break
        if n in reached:
            continue
        result = search(n,profile,1500)
        if result["status"] == "witness":
            reached.add(n)
        print(json.dumps(dict(target=n,profile=profile,**result)),flush=True)
