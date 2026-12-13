"""Re-use the authenticated plan and run only the unresolved tasks."""
import json, os
from hashlib import sha256, file_digest
from pathlib import Path
from zipfile import ZipFile
from collections import Counter

here=Path(__file__).resolve().parent
out=Path("evidence")
prior="d0120f8bdfa06b4cc8965c8a76bce9e39b664194"
replay="5416-0-5-1-2"
def archive(name,digest):
    p=here/name
    assert sha256(p.read_bytes()).hexdigest()==digest
    z=ZipFile(p)
    assert z.read("head.txt").decode().strip()==prior
    for line in z.read("SHA256SUMS").decode().splitlines():
        h,n=line.split(maxsplit=1)
        assert sha256(z.read(n.removeprefix("./"))).hexdigest()==h
    return z

def plan():
    with archive("16093715381.zip","859f2a20e30ead17a08d2c5f4501bed4078e25d558e9226a821b6d7fe2bde66b") as z:
        assert int(z.read("collect.exit.txt"))==0
        r=json.loads(z.read("result.json"))
    with archive("16062349653.zip","07002321368403716b3ff1e2425e66765f762a2e13dbdd763654288baeb2151b") as z:
        assert int(z.read("plan.exit.txt"))==0
        sel=json.loads(z.read("selection.json"))
        assert sel["head"]==r["head"]==prior
        assert set(sel["probes"])==set(r["records"]) and len(sel["probes"])==64
        assert Counter(x["status"] for x in r["records"].values())=={"UNSAT":16,"UNKNOWN":47,"PROOF_NOT_VERIFIED":1}
        tags=[]
        for tag in sel["probes"]:
            x=r["records"][tag]
            assert x["head"]==prior and x["tag"]==tag
            assert x["solver_exit"]==(0 if x["status"]=="UNKNOWN" else 20)
            if x["status"]=="UNSAT":continue
            assert (x["status"]=="PROOF_NOT_VERIFIED")==(tag==replay)
            tags.append(tag)
            (out/(tag+".jsonl")).write_bytes(z.read(tag+".jsonl"))
        assert sorted(tags)==sorted(t for group in r["remaining"].values() for t in group)
    tags.remove(replay)
    tags.insert(0,replay)
    data=dict(head=os.environ["GITHUB_SHA"],source=prior,parents={p:dict(children=[t.rsplit("-",1)[1] for t in group]) for p,group in r["remaining"].items()},probes=tags)
    (out/"selection.json").write_text(json.dumps(data)+"\n")
    print(json.dumps(data))

def original():
    with open("original.zip","rb") as f:
        assert file_digest(f,"sha256").hexdigest()=="80265046c409ab1b44a4ad1022da11da61c6a7f3b985a5697164993cb86cc2b3"
    import shutil
    with ZipFile("original.zip") as z:
        assert z.read("head.txt").decode().strip()==prior and z.read("tag.txt").decode().strip()==replay
        assert int(z.read("solve.exit.txt"))==20
        assert z.read("core.jsonl")== (out/"core.jsonl").read_bytes()
        for line in z.read("SHA256SUMS").decode().splitlines():
            h,n=line.split(maxsplit=1)
            name=n.removeprefix("./")
            with z.open(name) as f:assert file_digest(f,"sha256").hexdigest()==h
        for name in ("proof.drat.gz","instance.cnf.gz"):
            with z.open(name) as src,open(name,"wb") as dst:shutil.copyfileobj(src,dst)
        for name in ("solve.command.txt","solve.exit.txt","proof-hash.stdout","encode.stdout","solve.stdout","check.exit.txt","programs.stdout"):
            (out/("prior-"+name)).write_bytes(z.read(name))
        assert json.loads(z.read("encode.stdout"))["sha256"]=="fda3d91f9d6ee53460d83ca18e385090aae873737a64226c6da39880509e834c"

if __name__=="__main__":
    import sys
    if sys.argv[1]=="plan":plan()
    elif sys.argv[1]=="original":original()
    else:
        assert sys.argv[1]=="collect"
        from residual_collect import collect
        collect()
