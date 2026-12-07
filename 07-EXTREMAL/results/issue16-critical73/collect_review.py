"""Join and verify the seven independent, SHA-bound receipts for this review."""
from hashlib import sha256
from pathlib import Path
import json
import os
import subprocess

head=os.environ["GITHUB_SHA"]
run=int(os.environ["GITHUB_RUN_ID"])
root=Path("evidence")
root.mkdir(exist_ok=True)
assert subprocess.check_output(["git","rev-parse","HEAD"],text=True).strip()==head
api=f"repos/catavecljr/binary-deletion-codes/actions/runs/{run}/artifacts?per_page=100"
items=json.loads(subprocess.check_output(["gh","api",api]))["artifacts"]
materials={}
reports={}
for label in ("reductions","words-46","words-47","joint-27","joint-28","joint-31","joint-33"):
    name=f"k73-replay-{label}-{head}"
    meta,=[a for a in items if a["name"]==name]
    assert meta["workflow_run"]["head_sha"]==head and meta["workflow_run"]["id"]==run and not meta["expired"]
    materials[label]={k:meta[k] for k in ("id","size_in_bytes","digest")}
    path=Path("briefs")/("k73-brief-"+label+"-"+head)
    assert (path/"head.txt").read_text().strip()==head
    if label.startswith("joint"):
        report=json.loads((path/"verdict.stdout").read_bytes())
        assert report["head"]==head and report["case"]==int(label[6:])
        assert (report["original_solver_exit"],report["replay_exit"],report["status"])==(20,0,"UNSAT")
        assert int((path/"check.exit.txt").read_bytes())==0 and b"s VERIFIED" in (path/"check.stdout").read_bytes()
    else:
        assert int((path/"compare.exit.txt").read_bytes())==0
        report=json.loads((path/"compare.stdout").read_bytes())
        if label=="reductions":
            assert report["steps"]==[21,16,10,34,4] and report["survivors"]==[[27,4],[28,236],[31,236],[33,1651]]
        else:
            side=int(label[6:])
            assert (report["q"],report["n"],report["pairs"],report["histogram"])==(435372+side,61348+(side==47),2628,[0,0,0,0,2628])
    target=root/label
    target.mkdir(exist_ok=True)
    for src in path.iterdir():
        if src.is_file():(target/src.name).write_bytes(src.read_bytes())
    reports[label]=report
(root/"head.txt").write_text(head+"\n")
result=dict(head=head,run=run,archives=materials,reports=reports,uniform_from=435419)
(root/"result.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps(dict(head=head,run=run,cases=4,pairs=5256,uniform_from=435419)))
