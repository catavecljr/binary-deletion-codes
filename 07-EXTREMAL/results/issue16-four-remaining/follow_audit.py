"""Bind new solver partitions to conclusions and retain each unresolved case."""
from collections import Counter
from hashlib import file_digest
import json
from pathlib import Path
import sys
from decide import HERE, verify
from follow import PROBES
from q21_partition import anchors


def small(output, mode, part):
    root = Path("evidence")
    case = root/"case"
    data = json.loads((case/("result.json" if mode=="follow" and part<len(PROBES) else "decision.json")).read_bytes())
    assert data["exit"] == int((case/"solver.exit.txt").read_text())
    if data["status"] == "UNSAT":
        assert data["exit"] == 20 and data["proof_exit"] == int((case/"verify.exit.txt").read_text()) == 0
        assert "s VERIFIED" in (case/"verify.stdout").read_text() and data["proof"]["archived"]
        with (case/"solver.drat.gz").open("rb") as raw:
            data["gzip_proof_sha256"] = file_digest(raw,"sha256").hexdigest()
    elif data["status"] == "SAT":
        profile = data.get("witness_profile",data.get("profile"))
        assert mode=="follow" and verify(profile,data["words"])==data["lcs"] and max(data["lcs"])<=4
    elif data["status"]=="RELAXATION_SAT":
        assert mode=="q21" and data["exit"]==10
    else:
        assert data["status"]=="UNKNOWN"
    assert int((root/"decision.exit.txt").read_text()) == 0
    output.mkdir(exist_ok=True)
    (output/"result.json").write_text(json.dumps(dict(head=(root/"head.txt").read_text().strip(),mode=mode,
                                                        index=part,decision=data))+"\n")


def aggregate(root, head):
    cases = {}
    for file in root.glob("quartet-digest-*/result.json"):
        report=json.loads(file.read_bytes())
        assert report["head"]==head
        key=(report["mode"],report["index"])
        assert key not in cases
        cases[key]=report["decision"]
    expected=anchors()
    assert set(cases)=={("q21",i) for i in range(17)} | {("follow",i) for i in range(6)}
    for i,(fixed,room) in enumerate(expected):
        r=cases["q21",i]
        assert r["part"]==i and list(map(tuple,r["fixed"]))==list(fixed) and r["residual"]==list(room)
    high={}
    for q in (14,18):
        d=root/f"quartet-few-{q}-{head}"
        assert (d/"head.txt").read_text().strip()==head and int((d/"check.exit.txt").read_text())==0
        high[q]=json.loads((d/f"{q}-summary.json").read_bytes())
    for i, target in enumerate(PROBES):
        assert cases["follow",i]["profile"]==target
    left=high[14]["universal_three"]
    assert left==(HERE/"q14n40-three-high-full.txt").read_text().splitlines()
    assert not high[18]["universal_three"] and not high[18]["universal_two"]
    groups=[cases["follow",i] for i in (3,4,5)]
    assert [p for g in groups for p in g["profiles"]]==left
    result=dict(head=head,
                q14_three_universal_excluded=cases["follow",0]["status"]=="UNSAT" or all(g["status"]=="UNSAT" for g in groups),
                q14_complete_witnesses=[g for g in groups if g["status"]=="SAT"],
                q18_needs_four_universal=True,
                parallel_1144_projections=[cases["follow",i]["status"] for i in (1,2)],
                q21_length57_excluded=all(cases["q21",i]["status"]=="UNSAT" for i in range(17)),
                q21_by_status=dict(Counter(cases["q21",i]["status"] for i in range(17))),
                q21_checked=[dict(fixed=c[0],status=cases["q21",i]["status"],cnf=cases["q21",i]["sha256"])
                             for i,c in enumerate(expected)])
    Path("evidence/follow-results.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({k:v for k,v in result.items() if k!="q21_checked"}))


if __name__=="__main__":
    if sys.argv[1]=="pack":
        small(Path("summary"),sys.argv[2],int(sys.argv[3]))
    else:
        aggregate(Path("parts"),sys.argv[2])
