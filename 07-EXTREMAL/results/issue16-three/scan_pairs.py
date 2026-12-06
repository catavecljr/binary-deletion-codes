"""Explore fixed-row variants and exact multiplicity-constrained third words.

Trace JSONL contains every executed fixed-pair query. Profile pruning uses
M4-RANK per-column lower bounds and exact projections of the given two rows
onto every two-letter alphabet. Only SAT yields an unrestricted existence result.
"""
import argparse
from collections import Counter
from functools import lru_cache
import itertools
import json
from pathlib import Path
import random
import subprocess
import time

DEFAULT = [
    ("66661111222888833000044445555", "77775555444433330088822221111", "03281403281540328540366667777"),
    ("66661111222233000088884445555", "77775555844488433330022221111", "03214803215480325480366667777"),
    ("66661118888222233000044445555", "77775555444433330022228888111", "03284032181854032540366667777"),
    ("66661111222233000044445558888", "77778855558444433330022221111", "03214032185403288540366667777"),
    ("86866681111222233000044445555", "77775555444433330022221118661", "03214032154032540366688887777"),
    ("66661111222233000044445558875", "78887785555444433330022221111", "03214032154032540366667777888"),
    ("81111000022223664444775555333", "88877666633337452722200001111", "55444336021115500777746668888"),
]


def lcs(a, b):
    row = [0] * (len(b) + 1)
    for x in a:
        previous, row = row, [0]
        for j, y in enumerate(b):
            row.append(previous[j] + 1 if x == y else max(row[-1], previous[j+1]))
    return row[-1]


@lru_cache(None)
def binary(a, b):
    if not a or not b:
        return ("0"*a + "1"*b,)
    return tuple("0"+s for s in binary(a-1, b)) + tuple("1"+s for s in binary(a, b-1))


@lru_cache(65536)
def pair_ok(a, b, x, y):
    return any(lcs(a, w) <= 4 and lcs(b, w) <= 4 for w in binary(x, y))


def rank(a, b, c):
    x, y, z = sorted((a, b, c))
    if not x:
        return 0
    return x*y if x+y+z > 8 else y+2*x-2


def histograms(a, b, q, n):
    syms = "".join(chr(48+i) for i in range(q))
    p, s = [[w.count(x) for x in syms] for w in (a, b)]
    rem_budget = 64 - 4*(3*n-8*q)
    projected = {}
    for i, j in itertools.combinations(range(q), 2):
        x, y = syms[i], syms[j]
        projected[i,j] = tuple("".join("0" if c==x else "1" for c in w if c in (x,y))
                                for w in (a, b))
    hist = []
    def visit(i, left, slack, full):
        if i == q:
            if not left:
                yield "".join(map(str, hist))
            return
        for v in range(max(0, left-4*(q-i-1)), min(4,left)+1):
            f = full + int(p[i]==s[i]==v==4)
            fee = rank(p[i],s[i],v) - 4*(p[i]+s[i]+v-8)
            if f>1 or fee>slack:
                continue
            if not all(pair_ok(*projected[j,i], hist[j], v) for j in range(i)):
                continue
            hist.append(v)
            yield from visit(i+1, left-v, slack-fee, f)
            hist.pop()
    yield from visit(0,n,rem_budget,0)


def mutate(w, rng, q):
    n = len(w)
    i, j = rng.randrange(n), rng.randrange(n)
    mode = rng.randrange(8)
    if mode < 2:
        c = chr(48+rng.randrange(q))
        return w[:i]+c+w[i+1:] if w.count(c)<4 else w
    if mode < 5:
        z = list(w); z[i],z[j] = z[j],z[i]
        return "".join(z)
    k = 1 if mode<7 else rng.randint(2,4)
    z, part = w[:i]+w[i+k:], w[i:i+k]
    return z[:j]+part+z[j:]


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--solver", type=Path, required=True)
    p.add_argument("--trace", type=Path, required=True)
    p.add_argument("--seed", type=int, default=1)
    p.add_argument("--pairs", type=int, default=300)
    p.add_argument("--per-pair", type=int, default=0, help="0 means all surviving histograms")
    p.add_argument("--seconds", type=int, default=240)
    p.add_argument("--budget", type=int, default=30000)
    p.add_argument("--warmstart", type=Path, action="append", default=[],
                   help="JSONL containing words=[A,B,C] or fixed=[A,B] records")
    p.add_argument("--only-warmstarts", action="store_true", help="skip random edits")
    args = p.parse_args()
    if min(args.pairs,args.seconds,args.budget,args.per_pair)<0:
        p.error("negative budget")
    q,n = 9,29
    pool = []
    def offer(w):
        if len(w)<2 or any(len(z)!=n or any(not "0"<=c<="8" for c in z) or
                            max(Counter(z).values())>4 for z in w):
            return
        if len(w)==2: w=(*w,"")
        a,b,h=w
        if lcs(a,b)<=4: pool.append((a,b,h))
    for t in DEFAULT:
        for j in range(3):offer((t[j-2],t[j-1],t[j]))
    for name in args.warmstart:
        for line in name.read_text(encoding="utf8").splitlines():
            rec=json.loads(line);t=rec.get("words",rec.get("fixed",[]))
            if len(t)==3:
                for j in range(3):offer((t[j-2],t[j-1],t[j]))
            elif len(t)==2:offer(t)
    rng = random.Random(args.seed);seen=set();counts=Counter()
    initial=pool.copy();rng.shuffle(initial)
    proc=subprocess.Popen([str(args.solver.resolve()),str(args.budget)],
                          stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True,bufsize=1)
    until=time.monotonic()+args.seconds
    try:
        with args.trace.open("w",encoding="utf8") as out:
            def log(x):
                print(json.dumps(x,separators=(",",":")), file=out, flush=True)
            log(dict(kind="settings",seed=args.seed,pairs=args.pairs,budget=args.budget,
                     seconds=args.seconds,per_pair=args.per_pair))
            while len(seen)<args.pairs and time.monotonic()<until:
                if initial:
                    a,b,h=initial.pop()
                elif args.only_warmstarts:break
                else:
                    a,b,h=rng.choice(pool)
                    for _ in range(rng.randint(1,5)):
                        if rng.randrange(2):a=mutate(a,rng,q)
                        else:b=mutate(b,rng,q)
                key=tuple(sorted((a,b)))
                if key in seen or lcs(a,b)>4:continue
                seen.add(key)
                targets=list(histograms(a,b,q,n))
                rng.shuffle(targets)
                if h:targets.sort(key=lambda s:sum(abs(int(v)-h.count(chr(48+i))) for i,v in enumerate(s)))
                if targets and len(pool)<1024:pool.append((a,b,h))
                log(dict(kind="pair",pair=len(seen),fixed=[a,b],feasible_histograms=len(targets)))
                for target in targets[:args.per_pair or None]:
                    if time.monotonic()>=until:break
                    hint=(" "+h) if h and target=="".join(str(h.count(str(i))) for i in range(q)) else ""
                    print(a,b,target+hint,file=proc.stdin,flush=True)
                    rec=json.loads(proc.stdout.readline())
                    assert rec["fixed"]==[a,b] and rec["target"]==target
                    counts[rec["status"]]+=1;log(dict(kind="result",pair=len(seen),result=rec))
                    if rec["status"]=="SAT":
                        u,v,w=rec["words"]
                        assert [u,v]==[a,b] and len(w)==n
                        assert target=="".join(str(w.count(str(i))) for i in range(q))
                        assert max(lcs(x,y) for x,y in itertools.combinations((u,v,w),2))<=4
                        print(json.dumps(rec));return
    finally:
        proc.stdin.close();proc.stdout.close()
        if proc.wait()!=0:raise RuntimeError("fixed-pair subprocess failed")
    print(json.dumps(dict(status="UNKNOWN",pairs=len(seen),queries=dict(counts))))


if __name__=="__main__":
    main()
