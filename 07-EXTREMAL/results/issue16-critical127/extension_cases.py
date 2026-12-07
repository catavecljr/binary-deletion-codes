"""Refine only the undecided prefix classes using their individual stabilizers."""
from collections import Counter
from hashlib import sha256
import json
import os
from pathlib import Path
import sys
from zipfile import ZipFile
from prefix_cases import partition, load, sizes

here=Path(__file__).resolve().parent
out=Path("evidence")
prior="bb53f85d88c1e241c618fcded3a1d2d0b00b3ccb"

def first():
    p=here/"first-prefix-results.zip"
    assert sha256(p.read_bytes()).hexdigest()=="5765ab392e156428e58950f04e19401b6dae153c64182982a8138d7b63752e7f"
    with ZipFile(p) as z:
        assert z.read("head.txt").strip()==prior.encode() and int(z.read("collect.exit.txt"))==0
        for line in z.read("SHA256SUMS").decode().splitlines():
            h,n=line.split(maxsplit=1);assert sha256(z.read(n.removeprefix("./"))).hexdigest()==h
        r=json.loads(z.read("result.json"))
    assert (r["head"],r["prior"])==(prior,143)
    assert Counter(x["status"] for x in r["records"].values())=={"UNKNOWN":11,"UNSAT":13}
    for t,x in r["records"].items():assert x["solver_exit"]==(20 if x["status"]=="UNSAT" else 0)
    return r

def plan():
    r=first();tags=[];parents={}
    with load("prior-geometries.zip","c609625d7f8f9c851115b1ba69deba5dcfa59ab13c3646e338741a43d43b98ca") as z:
        for i,k in sizes.items():
            raw=z.read(f"global-{i}.jsonl")
            aut,classes=partition(json.loads(raw),k)
            for pref in classes:
                tag=str(i)+"-"+"-".join(map(str,pref))
                if r["records"][tag]["status"]=="UNSAT":continue
                stabilizer=[j for j,(_,a) in enumerate(aut) if tuple(a[h] for h in pref)==pref]
                assert stabilizer
                children={}
                for h in sorted(set(range(10))-set(pref)):
                    rep,j=min((aut[j][1][h],j) for j in stabilizer)
                    assert tuple(aut[j][1][v] for v in (*pref,h))==(*pref,rep)
                    children.setdefault(rep,[]).append(dict(letter=h,automorphism=j))
                assert sum(map(len,children.values()))==10-k
                for rep in children:
                    child=tag+"-"+str(rep);tags.append(child)
                    (out/(child+".jsonl")).write_bytes(raw)
                parents[tag]=dict(stabilizer=stabilizer,children=children)
    assert set(parents)=={t for t,row in r["records"].items() if row["status"]=="UNKNOWN"}
    assert len(tags)==len(set(tags))<=80
    data=dict(head=os.environ["GITHUB_SHA"],source=prior,parents=parents,probes=tags)
    (out/"selection.json").write_text(json.dumps(data)+"\n")
    print(json.dumps(dict(parents=len(parents),ordered_choices=sum(10-len(t.split("-")[1:]) for t in parents),orbits=len(tags))))

def collect():
    sel=json.loads(Path("inputs/selection.json").read_bytes())
    head=os.environ["GITHUB_SHA"];assert sel["head"]==head
    results={}
    for tag in sel["probes"]:
        p=Path("briefs")/f"extension127-brief-{tag}-{head}"
        x=json.loads((p/"result.json").read_bytes())
        assert (x["head"],x["tag"],x["solver_exit"])==(head,tag,int((p/"solve.exit.txt").read_bytes()))
        assert x["physical_cnf"]==json.loads((p/"encode.stdout").read_bytes())["sha256"]
        if x["status"]=="UNSAT":
            assert x["solver_exit"]==20 and int((p/"check.exit.txt").read_bytes())==0 and (p/"verdict.stdout").read_text().strip()=="s VERIFIED"
        else:assert x["status"] in {"UNKNOWN","RELAXATION_SAT","PROOF_NOT_VERIFIED"}
        results[tag]=x
    groups={t:[t+"-"+x for x in p["children"] if results[t+"-"+x]["status"]!="UNSAT"] for t,p in sel["parents"].items()}
    data=dict(head=head,original_geometries_excluded=143,earlier_prefixes_excluded=13,records=results,remaining=groups)
    (out/"result.json").write_text(json.dumps(data)+"\n")
    print(json.dumps(dict(status=Counter(x["status"] for x in results.values()),remaining=groups)))

if __name__=="__main__":
    if sys.argv[1]=="plan":plan()
    else:
        assert sys.argv[1]=="collect"
        collect()
