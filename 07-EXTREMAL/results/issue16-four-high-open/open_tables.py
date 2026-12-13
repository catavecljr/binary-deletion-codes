"""Test full spectra from the audited PR 28 survivors on 12 and 14 letters."""
from collections import Counter
from hashlib import sha256
import json
import os
from pathlib import Path
import sys
from zipfile import ZipFile

here = Path(__file__).resolve().parent
head = os.environ["GITHUB_SHA"]
out = Path("evidence")
sys.path[:0] = [str(here.parent / p) for p in
                ("issue16-four-remaining", "issue16-four-remaining/h6-next", "issue16-mixed-orders")]
from decide import quartet
from batch import check_words

def inputs():
    src = here / "accepted-summary.zip"
    assert sha256(src.read_bytes()).hexdigest() == "2a33fa482df1b178a5152c16f91ac490aff769b98e33af74d1a5e4f1eb73ebe3"
    with ZipFile(src) as z:
        assert z.read("head.txt").decode().strip() == "aab6d5f9568ebe0460af1de65101e28b93f01e15"
        assert int(z.read("combine.exit.txt")) == 0
        sums = dict((n,h) for h,n in (line.split(maxsplit=1) for line in z.read("full-package.SHA256SUMS").decode().splitlines()))
        regions = json.loads(z.read("orders-review-results.json"))["coverage"]["single"]
    rows = []
    for q,n,count in [(12,35,63),(14,40,51)]:
        name = f"single-open-{q}.txt"
        data = (here/name).read_bytes()
        assert sha256(data).hexdigest() == sums["./source/"+name]
        table = data.decode().splitlines()
        assert len(set(table)) == len(table) == regions[str(q)]["open_after_negative_projections"] == count
        for i,p in enumerate(table):
            cols = [tuple(map(int,c)) for c in p.split()]
            assert len(cols) == q and all(len(c)==4 and 0<sum(c) and max(c)<=4 for c in cols)
            assert sum(all(c) for c in cols)==4 and tuple(map(sum,zip(*cols))) == (n,)*4
            rows.append(dict(q=q,n=n,number=i,profile=p))
    return rows

def verify(row, decision):
    assert decision["profile"] == row["profile"]
    if decision["status"] == "SAT":
        words = check_words(row["profile"],decision["words"],decision["lcs"])
        assert decision["exit"]==10 and len(words)==4 and all(len(w)==row["n"] for w in words)
        return words
    if decision["status"] == "UNSAT":
        assert decision["exit"]==20 and decision["proof_exit"]==0 and decision["proof"]["archived"]
    else:
        assert decision["status"]=="UNKNOWN"

def run(part):
    records = []
    for i,r in enumerate(inputs()):
        if i%38 != part: continue
        folder = out/f"case-{i}"
        dec = quartet(r["profile"],Path("solver/bin"),folder,900)
        verify(r,dec)
        assert int((folder/"solver.exit.txt").read_bytes()) == dec["exit"]
        if dec["status"]=="UNSAT":
            assert int((folder/"verify.exit.txt").read_bytes())==0
            assert "s VERIFIED" in (folder/"verify.stdout").read_text().splitlines()
            assert (folder/"solver.drat.gz").is_file()
        records.append(dict(**r,decision=dec))
    assert len(records)==3
    (out/"decisions.json").write_text(json.dumps(records)+"\n")

def collect():
    rows=inputs()
    checked={}
    for p in range(38):
        d=Path("parts")/f"four-open-brief-{p}-{head}"
        assert (d/"head.txt").read_text().strip()==head and int((d/"solve.exit.txt").read_bytes())==0
        for i,r in zip(range(p,len(rows),38),json.loads((d/"decisions.json").read_bytes()),strict=True):
            dec=r.pop("decision")
            assert i not in checked and r==rows[i]
            verify(r,dec)
            checked[i]=dict(r,decision=dec)
    assert sorted(checked)==list(range(114))
    counts={q:Counter(r["decision"]["status"] for r in checked.values() if r["q"]==q) for q in [12,14]}
    result=dict(head=head,counts=counts,records=[checked[i] for i in range(len(rows))])
    (out/"coverage.json").write_text(json.dumps(result)+"\n")
    print(json.dumps(counts))

if __name__=="__main__":
    if sys.argv[1]=="plan":
        assert len(inputs())==114
        print(json.dumps(list(range(38))))
    elif sys.argv[1]=="solve":run(int(sys.argv[2]))
    else:
        assert sys.argv[1]=="collect"
        collect()
