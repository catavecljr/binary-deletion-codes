"""Check the complete length-13 four-symbol and length-20 six-symbol exclusions."""
from collections import Counter
from pathlib import Path
import json
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"issue16-small-triples"))
from combine import check_inventory, original_sha

def main(head,spectra,orders):
    expected={}
    for q,n,count in ((4,13,158),(6,20,2)):
        folder=spectra/f"four-spectra-{q}-{n}-{head}"
        check_inventory(folder,head)
        lines=(folder/"targets.txt").read_text().splitlines()
        assert len(lines)==count and sorted(set(lines))==lines
        expected.update(((q,n,i),s) for i,s in enumerate(lines))
    seen=set()
    tally=Counter()
    for part in range(12):
        folder=orders/f"four-orders-{part}-{head}"
        check_inventory(folder,head)
        for line in (folder/"raw/decisions.jsonl").read_text().splitlines():
            r=json.loads(line)
            key=q,n,i=r["q"],r["n"],r["orbit"]
            if key not in expected:
                continue
            path=folder/"raw"/f"{q}-{n}-{i}"
            assert key not in seen and r["profile"]==expected[key]
            seen.add(key)
            assert (r["status"],r["exit"],r["proof_exit"])==("UNSAT",20,0)
            assert (path/"verify.exit.txt").read_text().strip()=="0"
            assert "s VERIFIED" in (path/"verify.stdout").read_text()
            assert original_sha(path/"instance.cnf.gz")==r["instance"]["sha256"]
            assert original_sha(path/"solver.drat.gz")==r["proof"]["sha256"]
            tally[q]+=1
    assert seen==set(expected)
    print(json.dumps(dict(unsatisfiable=tally)))

if __name__=="__main__":
    main(sys.argv[1],Path(sys.argv[2]),Path(sys.argv[3]))
