"""Exact word orders and necessary rank-image choices for an individual dense core."""
import argparse
from collections import defaultdict
from functools import lru_cache
import hashlib
import itertools
import json
from pathlib import Path
import tempfile

from endpoint_cnf import Formula, Row, binary, compatible, neg, parse_cols, rank_cost
from pack_catalog import bits, oriented_bytes, reorient

PAIRS = tuple(itertools.combinations(range(3), 2))


def heights(f, rows, cols, a, b):
    left, right = rows[a], rows[b]
    ranks = {}
    for c, col in enumerate(cols):
        for i, j in itertools.product(range(col[a]), range(col[b])):
            lo = 1 + min(i, j)
            hi = 4 - min(col[a]-1-i, col[b]-1-j)
            h = [True if k <= lo else False if k > hi else f.var() for k in range(1, 6)]
            for k in range(1, 4):
                f.clause(neg(h[k]), h[k-1])
            key = (c, i), (c, j)
            ranks[key] = h
            for k in range(1, 4):
                if i:
                    f.clause(neg(ranks[(c, i-1), (c, j)][k]), h[k])
                if j:
                    f.clause(neg(ranks[(c, i), (c, j-1)][k]), h[k])
    # All strict product-order chains must increase in height at each step.
    for (p, q), x in ranks.items():
        for (u, v), y in ranks.items():
            if p == u or q == v:
                continue
            i, j = left.lt(p, u), right.lt(q, v)
            if i is False or j is False:
                continue
            for k in range(4):
                f.clause(neg(i), neg(j), neg(x[k]), y[k+1])
    return ranks


def occurrence_symmetry(f, cols, rows):
    for a, b in itertools.combinations(range(len(cols)), 2):
        if cols[a] == cols[b]:
            f.clause(rows[0].lt((a, 0), (b, 0)))
    # Reversing all words and renaming equal columns preserves the previous
    # conditions. Reversal interchanges the first comparison and negated last.
    unique = [i for i, c in enumerate(cols) if cols.count(c) == 1]
    if len(unique) >= 2:
        a, b = unique[:2]
        f.clause(rows[0].lt((a, 0), (b, 0)), rows[0].lt((a, cols[a][0]-1), (b, cols[b][0]-1)))


def projections(f, cols, rows):
    for a, b in itertools.combinations(range(len(cols)), 2):
        choices = []
        for r, row in enumerate(rows):
            table = {}
            for w in binary(cols[a][r], cols[b][r]):
                p = f.var()
                table[w] = p
                for lit in row.project_literals(a, b, w):
                    f.clause(-p, lit)
            f.clause(*table.values())
            choices.append(table)
        for i, j in itertools.permutations(range(3), 2):
            for w, p in choices[i].items():
                valid = [v for t, v in choices[j].items() if compatible(w, t)]
                if len(valid) != len(choices[j]):
                    f.clause(-p, *valid)


def image_constraints(f, cols, ranks, owners):
    for a, c in enumerate(cols):
        for i, j, k in itertools.product(*map(range, c)):
            axes = [ranks[0,1][(a,i),(a,j)], ranks[0,2][(a,i),(a,k)], ranks[1,2][(a,j),(a,k)]]
            feasible = [[t for t in range(4) if h[t] is not False and h[t+1] is not True] for h in axes]
            for x, y, z in itertools.product(*feasible):
                conflict = [lit for h, t in zip(axes, (x, y, z)) for lit in (neg(h[t]), h[t+1])]
                f.clause(*conflict, owners[a][16*x+4*y+z])


def at_most_one(f, xs):
    if len(xs) < 2:
        return
    prev = xs[0]
    for x in xs[1:-1]:
        p = f.var()
        f.clause(-prev, p)
        f.clause(-x, p)
        f.clause(-prev, -x)
        prev = p
    f.clause(-prev, -xs[-1])


@lru_cache(None)
def catalogue(directory, col, slack):
    folder = Path(directory)
    kind = "".join(map(str, sorted(col, reverse=True)))
    path = folder / (kind+".tsv")
    meta = json.loads(path.with_suffix(".tsv.json").read_text())
    assert (meta["type"], meta["extra"], meta["parts"], meta["part"], meta["rule"]) == (kind, slack, 1, 0, "cut-holes")
    lut = oriented_bytes(col)
    def orient(m):
        ans = 0
        for i in range(8):
            ans |= lut[i][(m>>(8*i))&255]
        return ans
    all_masks = [orient(int(line.split()[0],16)) for line in path.read_text().splitlines()]
    assert len(all_masks) == len(set(all_masks)) == meta["masks"]
    allowed = {}
    if slack == 0:
        assert meta["all_triples"]
        nr = 0
        for line in path.with_suffix(".tsv.all").read_text().splitlines():
            mask, holes, *triple = line.split()
            assert int(holes,16) == 0
            m = orient(int(mask,16))
            byaxis = allowed.setdefault(m, [set(),set(),set()])
            for a, matrix in enumerate(reorient(col, tuple(triple))):
                byaxis[a].add(matrix)
            nr += 1
        assert nr == sum(r[0] for r in meta["by_size"]) and set(allowed) == set(all_masks)
    return sorted(all_masks), allowed


def rank_tables(f, cols, ranks, owners, directory):
    slack = 64 - sum(map(rank_cost, cols))
    mask_choices = []
    for a, col in enumerate(cols):
        masks, matrices = catalogue(str(directory), col, slack)
        choices = [f.var() for _ in masks]
        f.clause(*choices)
        at_most_one(f, choices)
        cells = [[] for _ in range(64)]
        for m, p in zip(masks, choices):
            for t in bits(m):
                f.clause(-p, owners[a][t])
                cells[t].append(p)
        for x, support in zip(owners[a], cells):
            f.clause(-x, *support)
        mask_choices.append(choices)
        if ranks is not None and matrices:
            for axis,(i,j) in enumerate(PAIRS):
                options = {}
                for m,p in zip(masks,choices):
                    supported = []
                    for matrix in sorted(matrices[m][axis]):
                        if matrix not in options:
                            h = f.var()
                            options[matrix] = h
                            for t,s in enumerate(matrix):
                                u,v = divmod(t,col[j])
                                dim = ranks[i,j][(a,u),(a,v)]
                                value = int(s)-1
                                f.clause(-h, dim[value])
                                f.clause(-h, neg(dim[value+1]))
                        supported.append(options[matrix])
                    f.clause(-p,*supported)
    if ranks is None:
        # Without words, equal columns may be sorted by their chosen masks.
        # Adjacent identical columns cannot choose the same nonempty mask.
        last = {}
        for a,col in enumerate(cols):
            if col in last:
                prev = mask_choices[last[col]]
                seen = False
                for p,q in zip(prev,mask_choices[a]):
                    f.clause(-q,seen)
                    nxt=f.var()
                    f.clause(neg(seen),nxt)
                    f.clause(-p,nxt)
                    f.clause(-nxt,seen,p)
                    seen=nxt
            last[col]=a
    for z in range(64):
        xs = [w[z] for w in owners]
        for x,y in itertools.combinations(xs,2):
            f.clause(-x,-y)
        if slack == 0:
            f.clause(*xs)


def write(profile, mode, directory, destination):
    cols=parse_cols(profile)
    if any(not min(c) for c in cols):
        raise ValueError("expected dense core")
    with tempfile.TemporaryFile("w+b") as body:
        f=Formula(body)
        ranks=None
        if mode != "packing":
            rows=[Row(counts,f) for counts in zip(*cols)]
            occurrence_symmetry(f,cols,rows)
            for r in rows:
                r.linear(f)
            ranks={(i,j): heights(f,rows,cols,i,j) for i,j in PAIRS}
            projections(f,cols,rows)
        if mode != "word":
            owners=[[f.var() for _ in range(64)] for c in cols]
            if ranks is not None:
                image_constraints(f,cols,ranks,owners)
            rank_tables(f,cols,ranks,owners,directory)
        sha=hashlib.sha256()
        with destination.open("wb") as out:
            header=f"p cnf {f.nvars} {f.nclauses}\n".encode("ascii")
            out.write(header)
            sha.update(header)
            body.seek(0)
            while block:=body.read(1<<20):
                out.write(block)
                sha.update(block)
        return dict(profile=profile,mode=mode,variables=f.nvars,clauses=f.nclauses,sha256=sha.hexdigest())


if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("profile")
    ap.add_argument("mode",choices=("packing","word","combined"))
    ap.add_argument("catalog",type=Path)
    ap.add_argument("destination",type=Path)
    args=ap.parse_args()
    print(json.dumps(write(args.profile,args.mode,args.catalog,args.destination)))
