"""Enumerate all three-row multiplicity profiles and test them against hosted projections."""
import argparse
from collections import Counter
from hashlib import sha256
from itertools import combinations, permutations
import json
from pathlib import Path
import sys
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
PRIOR = HERE.parent / "issue16-three"
sys.path.insert(0, str(PRIOR))
from endpoint_cnf import rank_cost
from q9_search import canonical, check_words, embedding, fmt, profile, project_words

ROWS = tuple(permutations(range(3)))
ARCHIVE_SHA = "1070186f7afada4890d12dfd5795687d1e2b6d5335c365af04be046a059cd6e8"


def enumerated_profiles(q, n):
    """Sort the alphabet lexicographically by its column of deficits, then quotient rows."""
    deficit = 4*q - n
    if not 0 <= deficit <= 4*q:
        return

    def next_row(previous, values, remaining):
        i = len(values)
        if i == q:
            if remaining == 0:
                yield tuple(values)
            return
        low = max(0, remaining - 4*(q-i-1))
        if i and all(row[i] == row[i-1] for row in previous):
            low = max(low, values[-1])
        for d in range(low, min(4, remaining) + 1):
            values.append(d)
            yield from next_row(previous, values, remaining-d)
            values.pop()

    def visit(previous):
        if len(previous) < 3:
            for row in next_row(previous, [], deficit):
                yield from visit(previous + (row,))
            return
        losses = tuple(zip(*previous))
        if any(tuple(sorted(tuple(c[i] for i in p) for c in losses)) < losses for p in ROWS[1:]):
            return
        yield tuple(sorted(tuple(4-d for d in c) for c in losses))

    yield from visit(())


def prior_receipts():
    zpath = HERE / "evidence/pr20.zip"
    assert sha256(zpath.read_bytes()).hexdigest() == ARCHIVE_SHA
    blocked, positive = {}, {}
    with ZipFile(zpath) as z:
        assert z.read("head.txt").strip() == b"1281d198d29968da6e874bc52c7ebb91dc967995"
        for name in sorted(z.namelist()):
            if not (name.startswith("inputs/") and name.endswith(("/queries.jsonl", "/packing.jsonl"))):
                continue
            for i, b in enumerate(z.open(name)):
                row = json.loads(b)
                rec = row.get("result", row)
                if rec["status"] == "UNSAT":
                    blocked.setdefault(profile(rec.get("core", rec["profile"])), (name, i))
                if rec["status"] == "SAT":
                    cols = profile(rec["profile"])
                    check_words(cols, rec["words"])
                    positive.setdefault(cols, (rec["words"], name, i))
    archive = PRIOR / "evidence/pr18.zip"
    from k4q29_spectra import P18
    assert sha256(archive.read_bytes()).hexdigest() == P18
    with ZipFile(archive) as z:
        assert z.read("audit.exit.txt").strip() == z.read("plain.exit.txt").strip() == b"0"
        catalog = json.loads(z.read("profiles.stdout").splitlines()[0])["ternary_catalog"]
        blocked[((4,4,4), (4,4,4))] = ("pr18:double-444", 0)
        for i, row in enumerate(catalog):
            cols = tuple(tuple(c) for c in row["columns"])
            if row["witness"] is None:
                blocked.setdefault(cols, ("pr18:ternary_catalog", i))
            else:
                check_words(cols, row["witness"])
                positive.setdefault(cols, (row["witness"], "pr18:ternary_catalog", i))
        for i, line in enumerate(z.read("cores.txt").decode().splitlines()):
            blocked.setdefault(profile(line), ("pr18:cores.txt", i))
    minimal = {}
    for cols in sorted(blocked, key=lambda c: (len(c),sum(map(sum,c)),c)):
        if not any(embedding(older, cols) for older in minimal):
            minimal[cols] = blocked[cols]
    return minimal, positive


def restore(full, words):
    """Insert every support-two column in opposite exterior blocks. Singletons use a prefix."""
    ids = [j for j,c in enumerate(full) if min(c)]
    rows = [[ids[ord(ch)-ord("0")] for ch in w] for w in words]
    left, right = [[] for _ in rows], [[] for _ in rows]
    for j,c in enumerate(full):
        support = [i for i,x in enumerate(c) if x]
        if len(support) in (1, 2):
            a = support[0]
            left[a].extend([j]*c[a])
            if len(support) == 2:
                b = support[1]
                right[b].extend([j]*c[b])
    restored = ["".join(chr(ord("0")+j) for j in left[i]+r+right[i][::-1]) for i,r in enumerate(rows)]
    check_words(full, restored)
    return restored


def run(q, n, dest, blocked, positive, all_profiles):
    count = Counter()
    answers = {}
    proved = False
    with (dest/f"{q}-{n}.jsonl").open("w", encoding="ascii") as f:
        for full in enumerated_profiles(q,n):
            count["orbits"] += 1
            if sum(map(rank_cost, full)) > 64:
                count["rank_excluded"] += 1
                continue
            dense = tuple(c for c in full if min(c))
            key = canonical(dense)
            if key not in answers:
                verdict = {"status":"UNKNOWN"}
                if not key:
                    verdict = dict(status="SAT", words=["","",""])
                else:
                    for bad,source in blocked.items():
                        injection = embedding(bad, key)
                        if injection:
                            verdict = dict(status="UNSAT", core=fmt(bad), source=source, injection=injection)
                            break
                    if verdict["status"] == "UNKNOWN":
                        for big,(words,source,index) in positive.items():
                            contraction = embedding(key, big)
                            if contraction:
                                small = project_words(key, words, *contraction)
                                check_words(key, small)
                                verdict = dict(status="SAT", words=small, source=[source,index])
                                break
                answers[key] = verdict
            verdict = answers[key]
            record = dict(profile=fmt(full), canonical_dense=fmt(key), **verdict)
            if verdict["status"] == "SAT":
                words = project_words(dense, verdict["words"], *embedding(dense, key)) if key else ["","",""]
                record["full_words"] = restore(full, words)
                proved = True
            print(json.dumps(record, separators=(",",":")), file=f)
            count[verdict["status"]] += 1
            if proved and not all_profiles:
                break
    unknown = sorted(fmt(key) for key,row in answers.items() if row["status"] == "UNKNOWN")
    (dest/f"unknown-{q}-{n}.txt").write_text("".join(w+"\n" for w in unknown),encoding="ascii")
    print(json.dumps(dict(q=q,n=n,has_witness=proved,exhausted=all_profiles or not proved,
                          counts=count,unknown_cores=len(unknown))),flush=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("q", type=int)
    ap.add_argument("n", type=int, nargs="+")
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--all", action="store_true")
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    blocked, positive = prior_receipts()
    for n in args.n:
        run(args.q, n, args.out, blocked, positive, args.all)


if __name__ == "__main__":
    main()
