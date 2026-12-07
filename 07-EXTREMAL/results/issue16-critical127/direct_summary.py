"""Join the seven prior decisions and every remaining complete-geometry joint test."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile
import json
import os

def seven():
    src=Path(__file__).with_name("first-probe-results.zip")
    assert sha256(src.read_bytes()).hexdigest()=="4c8d9f01725a650a7ac9113351b20e2b9e303adc460834199537362b4d9d634b"
    with ZipFile(src) as z:
        assert z.read("head.txt").decode().strip()=="5ea09a59b485706e745bdb9a37bf29240a00e681"
        assert int(z.read("collect.exit.txt"))==0
        for line in z.read("SHA256SUMS").decode().splitlines():
            expected,path=line.split(maxsplit=1)
            assert sha256(z.read(path.removeprefix("./"))).hexdigest()==expected
        rows=json.loads(z.read("collect.stdout"))
    assert len(rows)==9 and all(r["status"]=="UNSAT" and r["solver_exit"]==20 for r in rows)
    assert {r["tag"] for r in rows}==set("local-1 local-2 global-342 global-1935 global-3097 global-4123 global-4818 global-5319 global-5377".split())
    return {int(r["tag"][7:]):r for r in rows if r["tag"].startswith("global-")}

if __name__=="__main__":
    head=os.environ["GITHUB_SHA"]
    out=Path("evidence")
    plan=json.loads(Path("inputs/selection.json").read_bytes())
    cases=seven()
    local=set(cases)
    for p in Path("briefs").glob("*/result.json"):
        r=json.loads(p.read_bytes())
        i=int(r["tag"].removeprefix("global-"))
        assert r["head"]==head and i not in cases and r["tag"]==f"global-{i}"
        assert int((p.parent/"solve.exit.txt").read_bytes())==r["solver_exit"]
        assert r["physical_cnf"]==json.loads((p.parent/"encode.stdout").read_bytes())["sha256"]
        assert r["status"] in {"UNSAT","RELAXATION_SAT","PROOF_NOT_VERIFIED","UNKNOWN"}
        if r["status"]=="UNSAT":
            assert r["solver_exit"]==20 and int((p.parent/"check.exit.txt").read_bytes())==0
            assert (p.parent/"verdict.stdout").read_text().strip()=="s VERIFIED"
        cases[i]=r
    assert sorted(cases)==plan["all_geometries"] and sorted(set(cases)-local)==plan["scheduled"]
    open_ids=sorted(i for i,r in cases.items() if r["status"]!="UNSAT")
    data=dict(head=head,geometries=len(cases),prior=sorted(local),outcomes=Counter(r["status"] for r in cases.values()),open=open_ids,records=cases)
    (out/"result.json").write_text(json.dumps(data,sort_keys=True)+"\n")
    print(json.dumps({k:v for k,v in data.items() if k!="records"}))
