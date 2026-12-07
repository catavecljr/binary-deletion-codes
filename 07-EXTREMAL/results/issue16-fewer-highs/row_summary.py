from hashlib import sha256
import json
import os
from pathlib import Path
from row_budgets import inputs

head=os.environ["GITHUB_SHA"]
out={}
for h in range(1,6):
    rows=inputs(h)
    found={}
    for shard in range(12):
        root=Path("parts")/f"budget-rows-{h}-{shard}-{head}"
        for line in (root/"SHA256SUMS").read_text().splitlines():
            want,n=line.split(maxsplit=1)
            assert sha256((root/n.removeprefix("./")).read_bytes()).hexdigest()==want
        assert int((root/"test.exit.txt").read_text())==0 and (root/"head.txt").read_text().strip()==head
        data=json.loads((root/"rank-rows.json").read_bytes())
        assert (data["head"],data["h"],data["shard"],data["orbits"])==(head,h,shard,len(rows))
        assert [r["index"] for r in data["records"]]==list(range(shard,len(rows),12))
        for r in data["records"]:
            i=r["index"]
            assert r["high"]==rows[i]["high"] and i not in found
            found[i]=r["example"]
    assert sorted(found)==list(range(len(rows)))
    out[h]=dict(checked=len(rows),retained={i:v for i,v in found.items() if v is not None})
Path("evidence/coverage.json").write_text(json.dumps(dict(head=head,results=out),sort_keys=True)+"\n")
print(json.dumps({h:[v["checked"],len(v["retained"])] for h,v in out.items()}))
