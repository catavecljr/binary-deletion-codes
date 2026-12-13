import json, os
from collections import Counter
from pathlib import Path
out=Path("evidence")

def collect():
    sel=json.loads(Path("inputs/selection.json").read_bytes())
    head=os.environ["GITHUB_SHA"];assert sel["head"]==head
    results={}
    for tag in sel["probes"]:
        p=Path("briefs")/f"residual127-brief-{tag}-{head}"
        x=json.loads((p/"result.json").read_bytes())
        assert (x["head"],x["tag"],x["solver_exit"])==(head,tag,int((p/"solve.exit.txt").read_bytes()))
        assert x["physical_cnf"]==json.loads((p/"encode.stdout").read_bytes())["sha256"]
        if x["status"]=="UNSAT":
            assert x["solver_exit"]==20 and int((p/"check.exit.txt").read_bytes())==0 and (p/"verdict.stdout").read_text().strip()=="s VERIFIED"
        else:assert x["status"] in {"UNKNOWN","RELAXATION_SAT","PROOF_NOT_VERIFIED"}
        results[tag]=x
    groups={t:[t+"-"+x for x in p["children"] if results[t+"-"+x]["status"]!="UNSAT"] for t,p in sel["parents"].items()}
    data=dict(head=head,previous_extension_exclusions=16,original_geometries_excluded=143,earlier_prefixes_excluded=13,records=results,remaining=groups)
    (out/"result.json").write_text(json.dumps(data)+"\n")
    print(json.dumps(dict(status=Counter(x["status"] for x in results.values()),remaining=groups)))
