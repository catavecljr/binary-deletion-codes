"""Lift a SAT dense core returned by the projection solver to a full endpoint."""
import argparse
import json
from pathlib import Path


def lcs(a, b):
    row = [0] * (len(b) + 1)
    for x in a:
        diag = 0
        for j, y in enumerate(b, 1):
            old = row[j]
            row[j] = diag + 1 if x == y else max(row[j - 1], old)
            diag = old
    return row[-1]


def attach_edges(words, edges, start):
    prefix = [[],[],[]]
    suffix = [[],[],[]]
    for z, c in enumerate(edges, start):
        i, j = [k for k in range(3) if c[k] != "0"]
        prefix[i].extend([z] * int(c[i]))
        suffix[j][:0] = [z] * int(c[j])
    return [p + list(w) + s for p, w, s in zip(prefix, words, suffix)]


def lift(ray, t, words):
    if t < ray["first"]:
        raise ValueError("Endpoint below the ray")
    core = ray["core"]
    if any(isinstance(w, str) for w in words):
        words = [[ord(ch)-ord("0") for ch in w] for w in words]
    if len(words)!=3 or any(not (type(x) is int and 0<=x<len(core)) for w in words for x in w):
        raise ValueError("Bad core alphabet")
    cols = list(core)
    if ray["sparse"]:
        cols.append(ray["sparse"])
    for v, c in zip(ray["full_missing_row"], ("044", "404", "440")):
        cols.extend([c] * (v + t - ray["first"]))
    full = attach_edges(words, cols[len(core):], len(core))
    actual = ["".join(str(w.count(z)) for w in full) for z in range(len(cols))]
    q, n = 6+3*t, 21+8*t
    lengths = [lcs(full[i], full[j]) for i,j in ((0,1),(0,2),(1,2))]
    if cols!=actual or len(cols)!=q or any(len(w)!=n for w in full) or max(lengths)>4:
        raise ValueError("Lifted endpoint fails independent frequency/length/LCS checks")
    return dict(q=q,n=n,columns=cols,words=full,pair_lcs=lengths)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("ray_ledger", type=Path)
    p.add_argument("solver_jsonl", type=Path)
    p.add_argument("t",type=int)
    args=p.parse_args()
    rays=[json.loads(s) for s in args.ray_ledger.read_text().splitlines()]
    entries=[json.loads(s) for s in args.solver_jsonl.read_text().splitlines()]
    for item in entries:
        if item.get("status")!="SAT":
            continue
        for ray in rays:
            if (not ray["forbidden"] and ray["first"]<=args.t
                    and ray["core"]==item["profile"].split()):
                print(json.dumps(lift(ray,args.t,item["words"]),separators=(",",":")))
                return
    raise SystemExit("No matching SAT witness in the supplied ledger")


if __name__=="__main__":
    main()
