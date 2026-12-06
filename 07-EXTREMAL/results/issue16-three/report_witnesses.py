"""Reconstruct complete word certificates for all positive endpoints."""
import itertools
import json
from pathlib import Path
import sys
from expand_witness import lift,lcs
from k4q29_targets import full_words
from q9_search import records

rays_path,result,current=map(Path,sys.argv[1:])
rays=list(records(rays_path))
witnesses={r["profile"]:r["words"] for r in records(result/"coverage.jsonl") if r["status"]=="SAT"}
for t in range(1,11):
    for ray in rays:
        cols=" ".join(ray["core"])
        if ray["first"]<=t and cols in witnesses:
            print(json.dumps(lift(ray,t,witnesses[cols])))
            break
enough=set((Path(__file__).parent/"sufficient34.txt").read_text().splitlines())
for r in records(result/"four.jsonl"):
    if r["status"]=="SAT" and r["profile"] in enough:
        print(json.dumps(dict(q=29,n=74,**full_words(r["profile"].split(),r["words"]))))
        break
for p in sorted(current.rglob("fixed.stdout")):
    data=json.loads(p.read_text())
    if data["status"]=="SAT":
        words=data["words"]
        assert len(words)==3 and all(len(w)==29 and all(c in "012345678" for c in w)
                                    and all(w.count(c)<=4 for c in set(w)) for w in words)
        pairs=[lcs(a,b) for a,b in itertools.combinations(words,2)]
        assert max(pairs)<=4
        print(json.dumps(dict(q=9,n=29,words=words,pair_lcs=pairs)))
