"""Cover multiplicity profiles with exact solver receipts and deletion certificates."""

import argparse
import itertools
import json
import subprocess
from collections import Counter
from functools import lru_cache
from pathlib import Path

PERMS = tuple(itertools.permutations(range(3)))


def profile(s):
    cols = tuple(tuple(int(x) for x in c) for c in s.split())
    if not 1 <= len(cols) <= 16 or any(len(c) != 3 or max(c) > 4 for c in cols):
        raise ValueError("expected one through sixteen three-digit columns, digits 0..4")
    return cols


def fmt(cols):
    return " ".join("".join(map(str, c)) for c in cols)


@lru_cache(maxsize=131072)
def canonical(cols):
    return min(tuple(sorted(tuple(c[r] for r in p) for c in cols)) for p in PERMS)


def row_dominates(big, small):
    return all(x >= y for x, y in zip(big, small))


@lru_cache(maxsize=16384)
def row_sizes(cols):
    return [sorted(row, reverse=True) for row in zip(*cols)]


def embedding(small, big):
    """Inject small's columns into big, with a common permutation of the rows."""
    if len(small) > len(big):
        return None
    a, b = row_sizes(small), row_sizes(big)
    for p in PERMS:
        if not all(row_dominates(b[p[r]], a[r]) for r in range(3)):
            continue
        adjacent = [
            [j for j, y in enumerate(big) if all(x[r] <= y[p[r]] for r in range(3))]
            for x in small
        ]
        if not all(adjacent):
            continue
        owner = [-1] * len(big)

        def insert(i, seen):
            for j in adjacent[i]:
                if j in seen:
                    continue
                seen.add(j)
                if owner[j] < 0 or insert(owner[j], seen):
                    owner[j] = i
                    return True
            return False

        if all(insert(i, set()) for i in sorted(range(len(small)), key=lambda i: len(adjacent[i]))):
            return p, tuple(owner.index(i) for i in range(len(small)))
    return None


def project_words(small, big_words, p, colmap):
    # Take the first requested number of copies and delete all unused letters.
    inverse = {old: new for new, old in enumerate(colmap)}
    out = []
    for r, src in enumerate(p):
        remaining = [c[r] for c in small]
        keep = []
        for ch in big_words[src]:
            i = inverse.get(ord(ch) - ord('0'))
            if i is not None and remaining[i]:
                keep.append(chr(ord('0') + i))
                remaining[i] -= 1
        assert not any(remaining)
        out.append("".join(keep))
    return out


def lcs(a, b):
    row = [0] * (len(b) + 1)
    for x in a:
        prev, row = row, [0]
        for j, y in enumerate(b):
            row.append(prev[j] + 1 if x == y else max(row[-1], prev[j+1]))
    return row[-1]


def check_words(cols, words):
    assert len(words) == 3
    for r, w in enumerate(words):
        assert len(w) == sum(c[r] for c in cols)
        assert all(w.count(chr(ord('0') + i)) == c[r] for i, c in enumerate(cols))
    assert all(lcs(a, b) <= 4 for a, b in itertools.combinations(words, 2))


def records(path):
    with path.open(encoding="utf8") as f:
        for line in f:
            if line.strip():
                yield json.loads(line)


def log(f, rec):
    print(json.dumps(rec, separators=(",", ":")), file=f, flush=True)


def check_result(cols, rec):
    assert rec["profile"] == fmt(cols)
    assert rec["status"] in ("SAT", "UNSAT", "UNKNOWN")
    if rec["status"] == "SAT":
        check_words(cols, rec["words"])
    if rec["status"] == "UNSAT":
        indices = rec["core_indices"]
        assert indices == sorted(set(indices)) and all(0 <= i < len(cols) for i in indices)
        assert indices and fmt([cols[i] for i in indices]) == rec["core"]


class Worker:
    def __init__(self, exe, budget, plain=False, options=()):
        self.p = subprocess.Popen([str(exe), str(budget), *options] + (["--plain"] if plain else []),
                                  stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                  text=True, encoding="ascii", bufsize=1)

    def ask(self, cols):
        print(fmt(cols), file=self.p.stdin, flush=True)
        line = self.p.stdout.readline()
        if not line:
            raise RuntimeError(f"solver terminated: {self.p.poll()}")
        rec = json.loads(line)
        check_result(cols, rec)
        return rec

    def finish(self):
        self.p.stdin.close()
        self.p.stdout.close()
        rc = self.p.wait()
        if rc:
            raise RuntimeError(f"solver exit {rc}")


def previous(paths):
    out = set()
    for path in paths:
        for rec in records(path):
            if rec.get("status") == "UNSAT":
                out.add(canonical(profile(rec.get("core", rec["profile"]))))
            for item in rec.get("ternary_catalog", []):
                if item["witness"] is None:
                    out.add(canonical(tuple(map(tuple, item["columns"]))))
    return sorted(out, key=lambda x: (len(x), x))


def solve(args, inputs):
    worker = Worker(args.solver.resolve(), args.budget, options=args.solver_option)
    blocked, witnesses, asked = {}, {}, {}
    with (args.out/"queries.jsonl").open("w",encoding="utf8") as queries, (
            args.out/"coverage.jsonl").open("w",encoding="utf8") as coverage:

        def ask(cols, stage):
            if cols in asked:
                return asked[cols]
            rec = worker.ask(cols)
            i = len(asked)
            asked[cols] = (i, rec)
            log(queries, dict(id=i, stage=stage, result=rec))
            if rec["status"] == "UNSAT":
                core = profile(rec["core"])
                # Preserve a small antichain of obstructions. Receipts stay in the log.
                if not any(embedding(k,core) for k in blocked):
                    for k in list(blocked):
                        if embedding(core,k):
                            del blocked[k]
                    blocked[core] = i
            elif rec["status"] == "SAT":
                if len(witnesses) < 512:
                    witnesses[cols] = rec["words"]
            return i, rec

        def exclude(cols):
            for k,i in blocked.items():
                e = embedding(k,cols)
                if e:
                    return dict(status="UNSAT",query=i,rows=e[0],columns=e[1])
            return None

        hints = set(previous(args.prior))
        if args.hints:
            hints.update(profile(line) for line in args.hints.read_text().splitlines() if line.strip())
        for k in sorted(hints, key=lambda x: (len(x), x)):
            if not exclude(k):
                ask(k,"prior")

        # Weight a four-letter candidate by how many surviving input rows contain
        # its exact isomorphism class. Dominance is subsequently tested exactly.
        proposals = Counter()
        if args.probe_count:
            for x in inputs:
                if len(x)>4 and not exclude(x):
                    proposals.update({canonical(tuple(sorted(y))) for y in
                                      itertools.combinations((c for c in x if min(c)>0),4)})
            def priority(k):
                return (-proposals[k],-sum(map(sum,k)),k)
            for k in sorted(proposals,key=priority)[:args.probe_count]:
                if not exclude(k):
                    ask(k,"probe")

        for row,cols in enumerate(inputs):
            ans = exclude(cols)
            if ans is None:
                for k, w in witnesses.items():
                    e = embedding(cols,k)
                    if e:
                        ans = dict(status="SAT", words=project_words(cols,w,*e))
                        break
            if ans is None:
                i, rec = ask(cols,"target")
                if rec["status"] == "UNSAT":
                    ans = exclude(cols)
                    assert ans is not None
                elif rec["status"] == "SAT":
                    ans = dict(status="SAT", query=i, words=rec["words"])
                else:
                    ans = dict(status="UNKNOWN", query=i)
            if ans["status"]=="SAT":
                check_words(cols,ans["words"])
            log(coverage,dict(row=row,profile=fmt(cols),**ans))
            if args.stop_at_witness and ans["status"]=="SAT":
                break
    worker.finish()

    # Repeat the most expensive distinct obstruction cores with the unaccelerated
    # gap enumerator. Its own budget may expire. Every outcome is recorded.
    difficult = {}
    for _,rec in asked.values():
        if rec["status"]=="UNSAT":
            k = canonical(profile(rec["core"]))
            difficult[k] = max(difficult.get(k,0),rec["nodes"])
    chosen = sorted(difficult,key=lambda k:(-difficult[k],k))[:args.plain_count]
    with (args.out/"plain.jsonl").open("w",encoding="utf8") as f:
        if chosen:
            plain = Worker(args.solver.resolve(), args.plain_budget, plain=True)
            for k in chosen:
                rec = plain.ask(k)
                assert rec["plain"] and rec["status"]!="SAT"
                log(f,rec)
            plain.finish()


def verify(args,inputs):
    qs = []
    for q in records(args.out/"queries.jsonl"):
        assert q["id"]==len(qs)
        rec=q["result"]
        check_result(profile(rec["profile"]),rec)
        qs.append(rec)
    totals = Counter()
    for i,rec in enumerate(records(args.out/"coverage.jsonl")):
        cols=inputs[i]
        assert i==rec["row"] and fmt(cols)==rec["profile"]
        if rec["status"]=="UNSAT":
            q=qs[rec["query"]]
            assert q["status"]=="UNSAT"
            k=profile(q["core"])
            p,j=rec["rows"],rec["columns"]
            assert sorted(p)==[0,1,2] and len(j)==len(set(j))==len(k)
            assert all(0<=JJ<len(cols) for JJ in j)
            assert all(x[r]<=cols[JJ][p[r]] for x,JJ in zip(k,j) for r in range(3))
        elif rec["status"]=="SAT":
            check_words(cols,rec["words"])
        else:
            q=qs[rec["query"]]
            assert q["status"]==rec["status"]=="UNKNOWN" and q["profile"]==fmt(cols)
        totals[rec["status"]] += 1
    assert sum(totals.values())==len(inputs) or (args.stop_at_witness and totals["SAT"]>0)
    for rec in records(args.out/"plain.jsonl"):
        check_result(profile(rec["profile"]),rec)
        assert rec["plain"] and rec["status"]!="SAT"
    print(json.dumps(dict(inputs=len(inputs),coverage=dict(totals),queries=len(qs))))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--solver",type=Path)
    parser.add_argument("--solver-option",action="append",default=[],
                        help="additional solver argument, e.g. --solver-option=--rank-boxes")
    parser.add_argument("--cores",type=Path,required=True)
    parser.add_argument("--out",type=Path,required=True)
    parser.add_argument("--prior",action="append",type=Path,default=[])
    parser.add_argument("--hints",type=Path,help="subprofiles to replay before processing the input")
    parser.add_argument("--budget",type=int,default=3000000)
    parser.add_argument("--probe-count",type=int,default=128)
    parser.add_argument("--plain-count",type=int,default=2)
    parser.add_argument("--plain-budget",type=int,default=10000000)
    parser.add_argument("--stop-at-witness",action="store_true")
    parser.add_argument("--verify",action="store_true")
    args=parser.parse_args()
    if min(args.budget,args.probe_count,args.plain_count,args.plain_budget)<0:
        parser.error("negative budgets or counts")
    inputs=[profile(s) for s in args.cores.read_text(encoding="ascii").splitlines() if s.strip()]
    if not args.verify:
        if not args.solver:
            parser.error("--solver required except with --verify")
        args.out.mkdir(exist_ok=True,parents=True)
        solve(args,inputs)
    verify(args,inputs)


if __name__=="__main__":
    main()
