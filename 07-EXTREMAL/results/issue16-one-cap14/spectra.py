"""Exhaust the 13 remaining one-high sizes with full private spectra and a shared quartet order."""
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
from zipfile import ZipFile

here=Path(__file__).resolve().parent
res=here.parent
out=Path("evidence")
sys.path.insert(0,str(here))
from census import shape_inputs

def cases():
    path=here/"prior.zip"
    assert sha256(path.read_bytes()).hexdigest()=="c97aff2f175d5cc22ab21965ca9d2736ae5372ef37fbb6846ad6a0d82ed6e17c"
    with ZipFile(path) as z:
        assert z.read("head.txt").strip()==b"f0b6623d12910d88dc113951bd05335f51c682c0" and int(z.read("check.exit.txt"))==0
        r=json.loads(z.read("result.json"))
    inputs=shape_inputs()
    assert len(r["rows"])==35 and r["sizes"]==134 and len(r["surviving_high"])==7
    lines=[]
    for row in r["rows"]:
        sizes=inputs[tuple(row["high"])]
        assert row["sizes"]==len(sizes) and set(row["surviving"])<=set(sizes)
        lines.extend(row["surviving"])
    assert len(lines)==len(set(lines))==13
    for s in lines:assert sum(map(int,s.split()[1:5]))==13
    return lines

def spectra(i):
    s=cases()[i]
    (out/"selected.txt").write_text(s+"\n")
    args=[sys.executable,"-B",str(res/"issue16-four-remaining/few_high.py"),str(res),str(res/"issue16-four-remaining/extension-cores.txt"),"14","1","spectra",str(out/"kept.txt"),str(out/"exact.json"),"--sizes",str(out/"selected.txt"),"--length","39","--tables",str(out/"tables.txt")]
    (out/"enumerate.command.json").write_text(json.dumps(args)+"\n")
    with (out/"enumerate.stdout").open("wb") as a,(out/"enumerate.stderr").open("wb") as b:
        rc=subprocess.run(args,stdout=a,stderr=b).returncode
    (out/"enumerate.exit.txt").write_text(str(rc)+"\n");assert rc==0
    tables=(out/"tables.txt").read_text().splitlines()
    assert len(tables)==len(set(tables))==json.loads((out/"exact.json").read_bytes())["tables"]
    for line in tables:
        cols=[tuple(map(int,c)) for c in line.split()]
        assert len(cols)==14 and tuple(map(sum,zip(*cols)))==(39,)*4
        assert sorted(sum(x>0 for x in c) for c in cols)==[3]*13+[4]
    (out/"result.json").write_text(json.dumps(dict(number=i,size=s,count=len(tables)))+"\n")

def targets():
    sizes=cases();allrows=set();counts=[]
    for i,s in enumerate(sizes):
        p,=Path("parts").glob(f"capspec-{i}-*/tables.txt")
        assert (p.parent/"head.txt").read_bytes()==(out/"head.txt").read_bytes()
        assert int((p.parent/"enumerate.exit.txt").read_bytes())==0
        tables=set(p.read_text().splitlines())
        assert json.loads((p.parent/"result.json").read_bytes())==dict(number=i,size=s,count=len(tables))
        counts.append(len(tables));allrows.update(tables)
    rows=sorted(allrows)
    (out/"all.txt").write_text("".join(s+"\n" for s in rows))
    (out/"sizes.json").write_text(json.dumps(dict(sizes=sizes,counts=counts,total=len(rows)))+"\n")
    print(json.dumps(dict(sizes=counts,total=len(rows))))

def solve(i):
    sys.path[:0]=[str(res/p) for p in ("issue16-four-small","issue16-mixed-orders","issue16-four-remaining","issue16-four-remaining/h6-next")]
    from profile_batch import solve as decide
    from batch import check_words
    rows=Path("prep/all.txt").read_text().splitlines();width=48;arr=[]
    for group in range(i,(len(rows)+width-1)//width,32):
        block=rows[width*group:width*(group+1)]
        d=decide(block,Path("solver/bin"),out/f"group-{group}",300)
        assert d.pop("profiles")==block
        if d["status"]=="SAT":
            assert d["exit"]==10 and d["witness_profile"] in block
            w=check_words(d["witness_profile"],d["words"],d["lcs"])
            assert len(w)==4 and all(len(a)==39 for a in w) and len(set.intersection(*map(set,w)))==1
        elif d["status"]=="UNSAT":
            assert (d["exit"],d["proof_exit"])==(20,0)
            assert "s VERIFIED" in (out/f"group-{group}/verify.stdout").read_text().splitlines()
        else:assert d["status"]=="UNKNOWN"
        arr.append(dict(group=group,first=group*width,count=len(block),decision=d))
    (out/"decisions.json").write_text(json.dumps(arr)+"\n")

def collect():
    rows=Path("prep/all.txt").read_text().splitlines();records={}
    for i in range(32):
        p,=Path("briefs").glob(f"capdec-{i}-*/decisions.json")
        assert (p.parent/"head.txt").read_bytes()==(out/"head.txt").read_bytes() and int((p.parent/"check.exit.txt").read_bytes())==0
        for r in json.loads(p.read_bytes()):
            g=r["group"];assert g not in records and g%32==i and r["first"]==48*g and r["count"]==len(rows[48*g:48*(g+1)])
            records[g]=r
    assert sorted(records)==list(range((len(rows)+47)//48))
    statuses=Counter();witnesses=[]
    for r in records.values():
        d=r["decision"];statuses[d["status"]]+=r["count"]
        if d["status"]=="SAT":witnesses.append(dict(words=d["words"],profile=d["witness_profile"],lcs=d["lcs"]))
    result=dict(partition=json.loads(Path("prep/sizes.json").read_bytes()),totals_by_group_status=statuses,witnesses=witnesses,records=records)
    (out/"result.json").write_text(json.dumps(result)+"\n");print(json.dumps(statuses))

if __name__=="__main__":
    if sys.argv[1]=="collect":collect()
    elif sys.argv[1]=="targets":targets()
    elif sys.argv[1]=="solve":solve(int(sys.argv[2]))
    else:spectra(int(sys.argv[1]))
