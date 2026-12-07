"""Necessary low-face multigraphs at k=135, before testing triple-set embeddings."""
from collections import Counter
from itertools import combinations, permutations, product
from pathlib import Path
import argparse
import json


def partitions(total, count, floor=1):
    if count == 0:
        if total == 0:
            yield ()
        return
    for first in range(floor, total // count + 1):
        for rest in partitions(total-first, count-1, first):
            yield (first, *rest)


def with_degrees(degrees):
    edges = list(combinations(range(len(degrees)), 2))
    def fill(i, remaining, weights):
        if i == len(edges):
            if not any(remaining):
                yield tuple(weights)
            return
        a,b = edges[i]
        low = remaining[a] if b == len(degrees)-1 else 0
        for m in range(low, min(remaining[a],remaining[b])+1):
            remaining[a] -= m
            remaining[b] -= m
            yield from fill(i+1,remaining,weights+[m])
            remaining[a] += m
            remaining[b] += m
    yield from fill(0,list(degrees),[])


def canonical(ell, weights, j):
    edges = list(combinations(range(len(ell)),2))
    index = {pair:i for i,pair in enumerate(edges)}
    # The 113 and 114 faces and each of their two strong points are distinct.
    # Swapping the two weak points only exchanges the two 134 faces.
    group = ([(0,1,2,3),(0,1,3,2)] if j else [()])
    offset = 4*j
    risk = []
    for prefix in group:
        for extra in permutations(range(offset,len(ell))):
            vertex = prefix + extra
            if tuple(ell[t] for t in vertex) != ell:
                continue
            risk.append(tuple(weights[index[tuple(sorted((vertex[a],vertex[b])))]] for a,b in edges))
    return min(risk)


def rows(j):
    # 2H + 8J = 4*sum ell; L=5, H=10-2J, J at most one.
    for size in range(max(2,4*j),6+j):
        marked = [()] if j == 0 else [v for v in product([1,2],repeat=4) if sum(v)<=5 and v[2]<=v[3]]
        for mark in marked:
            for free in partitions(5+j-sum(mark),size-len(mark)):
                ell = mark+free
                charges = ([1,1,3,3] if j else []) + [0]*len(free)
                degree = tuple(4*l-b for l,b in zip(ell,charges))
                for weights in with_degrees(degree):
                    if j and weights[0]:
                        continue
                    if weights == canonical(ell,weights,j):
                        yield dict(J=j,H=10-2*j,ell=ell,degree=degree,edge_multiplicities=weights)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out",type=Path)
    args = parser.parse_args()
    records = [r for j in (0,1) for r in rows(j)]
    if args.out:
        args.out.write_text("".join(json.dumps(r)+"\n" for r in records),encoding="utf8")
    counts = Counter((r["J"],len(r["ell"])) for r in records)
    print(json.dumps([dict(J=j,low_faces=v,count=n) for (j,v),n in sorted(counts.items())]))
