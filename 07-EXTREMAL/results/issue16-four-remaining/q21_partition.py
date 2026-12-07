"""Condition the 21-letter Hall relaxation on all extensions of its five forced columns."""
from collections import Counter
from functools import lru_cache
from hashlib import file_digest
from itertools import combinations, combinations_with_replacement, product
import json
from pathlib import Path
import sys
from tempfile import TemporaryFile

HERE = Path(__file__).resolve().parent
SMALL = HERE.parent / "issue16-four-small"
THREE = HERE.parent / "issue16-three"
MID = HERE.parent / "issue16-four-middle"
sys.path[:0] = list(map(str, (SMALL, THREE, MID)))
from charge_lp import rank
from dense_counts import binary_ok
from endpoint_cnf import Formula, neg
from experiment import compress, execute
from q9_search import canonical, profile
from shifted_layers import archived
import counts_cnf

FACES = tuple(combinations(range(4), 3))
CAP = (6, 10, 16, *((64, 16, 9, 4, 1, 3)*4))


@lru_cache(None)
def cost(c):
    faces = [tuple(c[i] for i in t) for t in FACES]
    z = list(map(rank, faces))
    h = [[max(0, sum(t)-8-j) for t in faces] for j in range(4)]
    local = tuple(v for i in range(4) for v in (z[i], *(h[j][i] for j in range(4)), int(sum(faces[i]) >= 11)))
    slack = (70+sum(z)+2*sum(h[1])+2*sum(h[2])-8*sum(c),
             50+sum(z)+2*sum(h[1])-6*sum(c), 32+sum(z)-4*sum(c))
    assert min(slack) >= 0
    return slack+local


def compatible(a, b):
    return binary_ok(tuple(sorted(zip(a, b))))


def anchors():
    groups = []
    checked = 0
    for two, three, four in product(combinations_with_replacement(range(5), 2),
                                    combinations_with_replacement(range(5), 2), range(5)):
        fixed = tuple((s, 4, 4, v) for s, vals in ((2, two), (3, three), (4, (four,))) for v in vals)
        checked += 1
        room = tuple(u-sum(v) for u, v in zip(CAP, zip(*map(cost, fixed))))
        if min(room) >= 0 and all(compatible(a, b) for a, b in combinations(fixed, 2)):
            groups.append((fixed, room))
    assert (checked, len(groups)) == (1125, 17)
    return groups


def hall(f, copies, fixed, cuts):
    base = {canonical(profile(k)) for k in archived(THREE/"evidence", 8)}
    base.add(canonical(profile("144 244 244 344 344 444 412 421")))
    available = set(copies) | set(fixed)
    cache = {}
    for cut in cuts:
        if isinstance(cut, str):
            tag, first, second = cut.split("-")
            pair = [tuple(map(int, col)) for col in (first, second)]
            assert tag == "binary" and not compatible(*pair)
            domains = [{v} & available for v in pair]
        else:
            face = tuple(cut["face"])
            perm = cut["permutation"]
            core = canonical(profile(cut["source"]))
            assert face in FACES and sorted(perm) == [0, 1, 2] and core in base
            domains = [{c for c in available if all(a[j] <= c[face[perm[j]]] for j in range(3))} for a in core]
        if any(not domain for domain in domains):
            continue
        witnesses = []
        minima = {}
        for mask in range(1, 1 << len(domains)):
            union = tuple(sorted(set().union(*(d for i, d in enumerate(domains) if mask >> i & 1))))
            minima[union] = max(minima.get(union, 0), mask.bit_count())
        for union, demand in minima.items():
            required = demand-sum(c in union for c in fixed)
            if required <= 0:
                continue
            variables = tuple(x for c in union for x in copies.get(c, ()))
            if required > len(variables):
                witnesses = [True]
                break
            key = (variables, required)
            if key not in cache:
                cache[key] = neg(counts_cnf.threshold_sum(f, ((x,1) for x in variables), required)[required])
            witnesses.append(cache[key])
        f.clause(*witnesses)


def encode(idx, out):
    fixed, room = anchors()[idx]
    rows = tuple(57-sum(col[i] for col in fixed) for i in range(4))
    bounds = {}
    for c in product(range(5), repeat=4):
        if sum(c[:3]) >= 10 or any(not compatible(a, c) for a in fixed):
            continue
        cap = min([16] + [u//v for u, v in zip(room, cost(c)) if v]
                  + [u//v for u,v in zip(rows,c) if v])
        if cap:
            bounds[c] = cap
    ledger = [json.loads(l) for l in (MID/"q21-cuts.jsonl").read_text().splitlines()]
    cuts = [cut for row in ledger for cut in row.get("new_hall_cuts", [])]
    assert len(cuts) == 258 and ledger[0]["q"] == 21 and ledger[0]["n"] == 57
    # Reuse the original unary arithmetic with the exact remaining capacities.
    counts_cnf.neg = neg
    with TemporaryFile("w+b") as stream:
        f = Formula(stream)
        copies = {c:[f.var() for _ in range(b)] for c,b in bounds.items()}
        for xs in copies.values():
            for low, high in zip(xs, xs[1:]):
                f.clause(-high, low)
        def bound(fn, limit, equal=False):
            xs = ((v, fn(c)) for c in copies if fn(c) for v in copies[c])
            bits = counts_cnf.threshold_sum(f, xs, limit+1)
            f.clause(neg(bits[limit+1]))
            if equal:
                f.clause(bits[limit])
        bound(lambda c:1, 16, True)
        for i, n in enumerate(rows):
            bound(lambda c:c[i], n, True)
        for j, maximum in enumerate(room):
            bound(lambda c:cost(c)[j], maximum)
        hall(f, copies, fixed, cuts)
        with out.open("wb") as target:
            target.write(f"p cnf {f.nvars} {f.nclauses}\n".encode())
            stream.seek(0)
            while block := stream.read(1 << 20):
                target.write(block)
    with out.open("rb") as stream:
        digest = file_digest(stream, "sha256").hexdigest()
    return dict(part=idx, fixed=fixed, residual=list(room), types=len(bounds),
                variables=f.nvars, clauses=f.nclauses, sha256=digest)


def solve(idx):
    dest = Path("evidence/case")
    dest.mkdir(parents=True)
    cnf, proof = dest/"instance.cnf", dest/"solver.drat"
    r = encode(idx, cnf)
    (dest/"encoding.json").write_text(json.dumps(r)+"\n")
    bins = Path("solver/bin").resolve()
    rc = execute(dest/"solver", [str(bins/"cadical"), "-t","950",str(cnf),str(proof)], 975)
    r.update(exit=rc,status="UNKNOWN")
    if rc == 20:
        code = execute(dest/"verify",[str(bins/"drat-trim"),str(cnf),str(proof),"-t","850"],875)
        r["proof_exit"] = code
        if code == 0 and "s VERIFIED" in (dest/"verify.stdout").read_text():
            r["status"] = "UNSAT"
    elif rc == 10:
        r["status"] = "RELAXATION_SAT"
    elif rc not in (0,124):
        raise RuntimeError(f"CaDiCaL exit {rc}")
    assert compress(cnf, True)["sha256"] == r["sha256"]
    if proof.exists():
        r["proof"] = compress(proof, rc == 20)
    (dest/"decision.json").write_text(json.dumps(r)+"\n")
    print(json.dumps(r))


if __name__ == "__main__":
    if sys.argv[1] == "anchors":
        print(json.dumps([dict(part=i, columns=f, residual=room) for i,(f,room) in enumerate(anchors())]))
    else:
        solve(int(sys.argv[1]))
