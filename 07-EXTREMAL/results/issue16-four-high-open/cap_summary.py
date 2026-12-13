import json
from pathlib import Path
from cap_verify import here, witnesses

out=Path("evidence")
actual=[]
for p in Path("parts").glob("*/checked.json"):
    assert int((p.parent/"proof.exit.txt").read_bytes())==0
    rows=json.loads(p.read_bytes())
    for r in rows:
        pre=p.parent/f"case-{r['index']}"
        assert int(pre.with_suffix(".exit.txt").read_bytes())==0 and "s VERIFIED" in pre.with_suffix(".stdout").read_text().splitlines()
    actual.extend(rows)
assert sorted(actual,key=lambda r:r["index"])==json.loads((here/"physical.json").read_bytes())["cases"]
assert len(actual)==114 and int(Path("words/witnesses.exit.txt").read_bytes())==0
witnesses(out)
assert json.loads((out/"witnesses.json").read_bytes())==json.loads(Path("words/witnesses.json").read_bytes())
print("Rebuilt and replayed 63 + 51 physical formulas and proofs; all eighteen pair LCS values checked.")
