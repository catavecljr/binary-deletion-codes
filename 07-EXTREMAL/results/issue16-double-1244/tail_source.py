"""Recover the remaining pure and single-1244 six-high graphs and their pinned projection catalogue."""
from collections import Counter
from hashlib import file_digest,sha256
from pathlib import Path
from zipfile import ZipFile
import json
import subprocess
import sys

here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
from reduction import configure
configure(here.parent)
from double import canonical,fmt
from remaining_mod4 import EDGES,table
from six_shapes import all_high

def highkey(special,ordinary):
    letters=[tuple(4 if i in EDGES[e] else 1 for i in range(4)) for e in ordinary]
    letters.extend(tuple(4 if i in EDGES[e] else 2 if i==mark else 1 for i in range(4)) for e,mark in special)
    return canonical(tuple(sorted(letters)))

if __name__=="__main__":
    out=Path("evidence")
    out.mkdir(exist_ok=True)
    api="repos/catavecljr/binary-deletion-codes/actions/artifacts/16041400539"
    original="e127426262680f19cae549c6e7f3befc4731766f"
    digest="cc0c7fb06b8222fe7aa2d8bfb7a1b5d77294915380d920b50a25c41391146679"
    data=json.loads(subprocess.check_output(["gh","api",api]))
    assert (data["workflow_run"]["head_sha"],data["workflow_run"]["id"],data["digest"])==(original,47776807861,"sha256:"+digest)
    src=out/"original-source.zip"
    with src.open("wb") as f:subprocess.run(["gh","api",api+"/zip"],stdout=f,check=True)
    with src.open("rb") as f:assert file_digest(f,"sha256").hexdigest()==digest
    with ZipFile(src) as z:
        for ln in z.read("SHA256SUMS").decode().splitlines():
            dig,name=ln.split(maxsplit=1)
            assert sha256(z.read(name.removeprefix("./"))).hexdigest()==dig
        assert z.read("head.txt").decode().strip()==original and int(z.read("source.exit.txt"))==0
        (out/"cores.json").write_bytes(z.read("cores.json"))
    wanted={}
    for t in (0,1):
        old,cut,rest=table(t)
        assert (len(old),len(cut),len(rest))==((32,29,17) if t==0 else (136,132,23))
        for orbit,value in rest.items():wanted[highkey(*orbit)]=t
    edges=[]
    for ordinal,(extras,high) in enumerate(all_high()):
        key=canonical(tuple(sorted(high)))
        if key in wanted:
            t=wanted[key]
            assert len(extras)==t
            edges.append(dict(ordinal=ordinal,high=fmt(high),special_count=t))
    assert Counter(g["special_count"] for g in edges)=={0:17,1:23}
    assert len({canonical(tuple(sorted(tuple(map(int,c)) for c in g["high"].split()))) for g in edges})==40
    (out/"graphs.json").write_text(json.dumps(edges)+"\n")
    print(json.dumps(dict(graphs=len(edges),source_zip=digest)))
