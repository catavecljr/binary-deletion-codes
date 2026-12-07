from collections import Counter
import json
from pathlib import Path
import sys

folder=Path(sys.argv[1])
def read(name):
    return [json.loads(line) for line in (folder/name).read_text().splitlines()]
graphs=read("graphs.jsonl")
cores=read("geometries.jsonl")
rows=read("price.stdout")
assert Counter(r["J"] for r in graphs)=={0:10,1:31}
assert Counter(r["J"] for r in cores)=={0:94,1:31}
assert len(rows)==len(cores) and all((r["index"],r["J"],r["vertices"])==(i,c["J"],c["k"])
                                      for i,(r,c) in enumerate(zip(rows,cores)))
assert all(r["result"] in ("open","row-cap","no-face") for r in rows)
print(json.dumps(dict(total=len(rows),status=Counter(r["result"] for r in rows),
                      remaining=[r["index"] for r in rows if r["result"]=="open"])))
