import json
import os
from pathlib import Path
from hashlib import file_digest
from single_private import work
head=os.environ["GITHUB_SHA"]
ids=work(None)
results=[]
for i in ids:
    root=Path("raw")/f"private-orbit-{i}-{head}"
    for line in (root/"SHA256SUMS").read_text().splitlines():
        h,n=line.split(maxsplit=1)
        with (root/n.removeprefix("./")).open("rb") as f:assert file_digest(f,"sha256").hexdigest()==h
    assert all(int(p.read_text())==0 for p in root.glob("*.exit.txt"))
    r=json.loads((root/"result.json").read_bytes())
    assert r["head"]==head and r["index"]==i
    results.append(r)
out=dict(head=head,selected=ids,records=results,remaining=[r["index"] for r in results if r["example"] is not None])
Path("evidence/coverage.json").write_text(json.dumps(out)+"\n")
print(len(ids),len(out["remaining"]),out["remaining"])
