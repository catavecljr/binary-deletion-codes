"""Independent exact-cover CNF over complete TSV catalogues for one profile.

Uses all admissible masks, including nonminimal ones. Chosen masks from the
same letter are explicitly exclusive. Each cube cell is used at most once.
"""

import argparse
import hashlib
import json
import tempfile
from collections import defaultdict
from pathlib import Path

from pack_catalog import actual, bits, cost, load_shards, profile, reorient


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--profile",required=True)
    p.add_argument("--catalog-dir",type=Path,required=True)
    p.add_argument("--cnf",type=Path,required=True)
    args=p.parse_args()
    cols=profile(args.profile)
    slack=64-sum(map(cost,cols))
    by=defaultdict(list)
    for path in args.catalog_dir.glob("*.tsv.json"):
        d=json.loads(path.read_text(encoding="ascii"))
        by[d["type"],d["extra"],d["parts"]].append(path)
    loaded={}
    nextvar=nclauses=0
    def var():
        nonlocal nextvar
        nextvar+=1
        return nextvar
    with tempfile.TemporaryFile("w+b") as body:
        def emit(lits):
            nonlocal nclauses
            body.write((" ".join(map(str,lits))+" 0\n").encode("ascii"))
            nclauses+=1
        def at_most_one(xs):
            if len(xs)<2:
                return
            prev=xs[0]
            for x in xs[1:-1]:
                v=var()
                emit((-prev,v))
                emit((-x,v))
                emit((-prev,-x))
                prev=v
            emit((-prev,-xs[-1]))
        cells=[[] for _ in range(64)]
        sizes=[]
        if slack<0:
            emit(())
        else:
            for c in cols:
                if not min(c):
                    sizes.append(0)
                    continue
                k="".join(map(str,sorted(c,reverse=True)))
                if k not in loaded:
                    opts=sorted((e,n) for kind,e,n in by if kind==k and e>=slack and len(by[k,e,n])==n)
                    if not opts:
                        raise ValueError("missing "+k)
                    e,n=opts[0]
                    loaded[k]=load_shards(by[k,e,n],k,e)
                ids=[]
                for m,ms in loaded[k].items():
                    if m.bit_count()<=cost(c)+slack:
                        mm=actual(c,reorient(c,ms))
                        w=var()
                        ids.append(w)
                        for t in bits(mm):
                            cells[t].append(w)
                emit(ids)
                at_most_one(ids)
                sizes.append(len(ids))
            for xs in cells:
                at_most_one(xs)
        digest=hashlib.sha256()
        with args.cnf.open("wb") as dest:
            header=f"p cnf {nextvar} {nclauses}\n".encode("ascii")
            digest.update(header)
            dest.write(header)
            body.seek(0)
            while b:=body.read(1024*1024):
                digest.update(b)
                dest.write(b)
        print(json.dumps(dict(profile=args.profile,slack=slack,domain_sizes=sizes,
                              variables=nextvar,clauses=nclauses,sha256=digest.hexdigest())))


if __name__=="__main__":
    main()
