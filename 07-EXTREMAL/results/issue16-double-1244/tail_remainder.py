"""Rebuild just the full tables not covered by the 101 previous UNSAT projections."""
from collections import Counter
from hashlib import sha256
import json
import os
from pathlib import Path
from zipfile import ZipFile

from reduction import save, lines
from tail_orders import load

here=Path(__file__).resolve().parent
out=Path("evidence")
tables,groups=load()
src=here/"six-tail-coverage.zip"
digest="7492073cd87350457073a3bc7cfd826eeb9916558583776e8e4c08d4d9e1b6f8"
assert sha256(src.read_bytes()).hexdigest()==digest
with ZipFile(src) as z:
    for line in z.read("SHA256SUMS").decode().splitlines():
        want,n=line.split(maxsplit=1)
        assert sha256(z.read(n.removeprefix("./"))).hexdigest()==want
    prev=json.loads(z.read("coverage.json"))
    assert int(z.read("finish.exit.txt"))==0 and prev["head"]==z.read("head.txt").decode().strip()=="76a6405b3e6231c524626ac93926b84d93dc1f71"
assert prev["graphs"]==40 and prev["groups"]==60 and prev["size"]==len(tables)
closed=set(map(int,prev["excluded"]))
assert len(closed)==579 and len({tuple(row[:2]) for row in prev["excluded"].values()})==101
assert not prev["witnesses"] and prev["open"]==sorted(set(range(len(tables)))-closed)
live=[dict(tables[i],original_index=i) for i in prev["open"]]
assert len(live)==795
with ZipFile(here/"six-tail-census.zip") as z:
    graphs=json.loads(z.read("graphs.json"))
counts=Counter(t["graph"] for t in live)
for g in graphs:
    stats=g["stats"]
    stats["before_shared"]=stats["remaining"]
    stats["remaining"]=counts[g["graph"]["ordinal"]]
save(out/"plan.json",dict(head=os.environ["GITHUB_SHA"],tables=live,shards=48))
save(out/"graphs.json",graphs)
save(out/"counts.json",dict(graphs=40,full_tables=len(tables),shared_excluded=len(closed),remaining=len(live),shards=48))
lines(out/"all-tables.jsonl",(dict(original_index=i,**row,shared=prev["excluded"].get(str(i))) for i,row in enumerate(tables)))
print(json.dumps(dict(full=len(tables),aligned_shared_proofs=101,closed=len(closed),remaining=len(live))))
