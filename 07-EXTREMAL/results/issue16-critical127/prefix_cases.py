"""Quotient high-letter prefixes by verified permutations of all columns, rows and paid faces."""
from collections import defaultdict
from hashlib import sha256
from itertools import permutations, product
import json
import os
from pathlib import Path
from zipfile import ZipFile

here=Path(__file__).resolve().parent
out=Path("evidence")
source="8ae606e5ffe3a77738d7fff0934d4f0673037aed"
sizes={5413:2,5416:3}

def load(name,digest):
    path=here/name
    assert sha256(path.read_bytes()).hexdigest()==digest
    z=ZipFile(path)
    assert z.read("head.txt").decode().strip()==source
    for line in z.read("SHA256SUMS").decode().splitlines():
        h,f=line.split(maxsplit=1)
        assert sha256(z.read(f.removeprefix("./"))).hexdigest()==h
    return z

def face_image(face,p):
    verts=face["vertices"]
    pos=sorted(range(3),key=lambda i:p[verts[i]])
    def shift(cols):return tuple(sorted("".join(c[i] for i in pos) for c in cols))
    return tuple(p[verts[i]] for i in pos),face["ell"],face["gap"],shift(face["P"]),shift(face["U"])

def symmetries(c):
    identity=tuple(range(7))
    cols=list(map(tuple,c["columns"]))
    assert c["k"]==7 and c["fees"]==[0]*7 and len(cols)==10 and all(x[5:]==(1,1) for x in cols)
    faces={face_image(t,identity) for t in c["faces"]}
    assert len(faces)==len(c["faces"])
    groups=defaultdict(list)
    for i,x in enumerate(cols):groups[x].append(i)
    result=[]
    for perm in permutations(range(5)):
        p=perm+(5,6)
        if faces!={face_image(t,p) for t in c["faces"]}:continue
        options=[]
        for x,src in groups.items():
            y=tuple(x[p.index(j)] for j in identity)
            if len(src)!=len(groups.get(y,())):break
            options.append([list(zip(src,z)) for z in permutations(groups[y])])
        else:
            for choices in product(*options):
                m=dict(pair for choice in choices for pair in choice)
                a=tuple(m[i] for i in range(10))
                assert sorted(a)==list(range(10))
                assert all(cols[a[i]][p[v]]==col[v] for i,col in enumerate(cols) for v in identity)
                result.append((p,a))
    assert result and len(set(result))==len(result)
    return result

def partition(c,k):
    autos=symmetries(c)
    classes={}
    for pref in permutations(range(10),k):
        rep,i=min((tuple(a[j] for j in pref),i) for i,(p,a) in enumerate(autos))
        classes.setdefault(rep,[]).append([pref,i])
    assert sum(map(len,classes.values()))==(90 if k==2 else 720)
    for rep,items in classes.items():
        for pref,i in items:assert tuple(autos[i][1][j] for j in pref)==rep
    return autos,classes

def plan():
    with load("prior-results.zip","c84c4216ca71e1c422e5415b56ef9d7662d773bde75bd259c118f9eeec884622") as z:
        r=json.loads(z.read("result.json"))
        assert r["head"]==source and r["open"]==sorted(sizes) and r["outcomes"]=={"UNKNOWN":2,"UNSAT":143}
        assert int(z.read("collect.exit.txt"))==0
    allcases={};tags=[]
    with load("prior-geometries.zip","c609625d7f8f9c851115b1ba69deba5dcfa59ab13c3646e338741a43d43b98ca") as z:
        assert int(z.read("plan.exit.txt"))==0
        for i,k in sizes.items():
            raw=z.read(f"global-{i}.jsonl")
            autos,classes=partition(json.loads(raw),k)
            covered={}
            for pref,items in sorted(classes.items()):
                tag=f"{i}-"+"-".join(map(str,pref))
                (out/(tag+".jsonl")).write_bytes(raw)
                covered[tag]=dict(prefix=pref,preimages=items)
                tags.append(tag)
            allcases[i]=dict(autos=autos,classes=covered)
    data=dict(head=os.environ["GITHUB_SHA"],probes=tags,cases=allcases)
    (out/"selection.json").write_text(json.dumps(data)+"\n")
    print(json.dumps({i:len(r["classes"]) for i,r in allcases.items()}))

def collect():
    sel=json.loads(Path("inputs/selection.json").read_bytes())
    head=os.environ["GITHUB_SHA"]
    assert sel["head"]==head
    records={}
    for tag in sel["probes"]:
        d=Path("briefs")/f"prefix127-brief-{tag}-{head}"
        r=json.loads((d/"result.json").read_bytes())
        assert r["head"]==head and r["tag"]==tag and int((d/"solve.exit.txt").read_bytes())==r["solver_exit"]
        assert json.loads((d/"encode.stdout").read_bytes())["sha256"]==r["physical_cnf"]
        if r["status"]=="UNSAT":
            assert r["solver_exit"]==20 and int((d/"check.exit.txt").read_bytes())==0 and (d/"verdict.stdout").read_text().strip()=="s VERIFIED"
        else:assert r["status"] in {"UNKNOWN","RELAXATION_SAT","PROOF_NOT_VERIFIED"}
        records[tag]=r
    unresolved={i:[tag for tag in case["classes"] if records[tag]["status"]!="UNSAT"] for i,case in sel["cases"].items()}
    s=dict(head=head,prior=143,records=records,unresolved=unresolved)
    (out/"result.json").write_text(json.dumps(s)+"\n")
    print(json.dumps(dict(covered=len(records),unresolved=unresolved)))


if __name__=="__main__":
    import sys
    if sys.argv[1]=="plan":plan()
    else:
        assert sys.argv[1]=="collect"
        collect()
