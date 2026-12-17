"""Rebuild the 307 Hall order formulas, byte-compare, then check the original DRATs."""
import gzip
import json
import os
import subprocess
import sys
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile

here=Path(__file__).resolve().parent
out=Path("evidence")
head=os.environ["GITHUB_SHA"]
index=json.loads((here/"physical.json").read_bytes())
source="16fee5da9fd174f40a4b8f91799f34c5ec1eafe6"
checker="2e3b2dc0ecf938addbd779d42877b6ed69d9a985"

def digest(raw):return sha256(raw).hexdigest()

def record(name,cmd):
    (out/(name+".command.json")).write_text(json.dumps(cmd)+"\n")
    with (out/(name+".stdout")).open("wb") as log,(out/(name+".stderr")).open("wb") as err:
        rc=subprocess.run(cmd,stdout=log,stderr=err).returncode
    (out/(name+".exit.txt")).write_text(str(rc)+"\n")
    assert rc==0,(cmd,rc)

def archive(label):
    meta=index[label]
    path=Path(str(meta["id"])+".zip")
    if not path.exists():
        n="fetch-"+label
        record(n,["gh","api","repos/catavecljr/binary-deletion-codes/actions/artifacts/%d/zip"%meta["id"]])
        (out/(n+".stdout")).replace(path)
    assert digest(path.read_bytes())==meta["sha256"]
    z=ZipFile(path)
    assert z.read("head.txt").decode().strip()==meta["head"]
    for row in z.read("SHA256SUMS").decode().splitlines():
        h,n=row.split(maxsplit=1)
        assert digest(z.read(n.removeprefix("./")))==h
    return z

def prepare():
    with archive("census") as z:
        assert int(z.read("collect.exit.txt"))==0
        tables=z.read("tables.txt")
        assert digest(tables)=="43e5be35830eb84ce4d56994adde1e790b651c096b55f817acc4ea92bdac1529"
    seq=tables.decode().splitlines()
    assert len(seq)==len(set(seq))==19480
    with archive("plan") as z:
        assert int(z.read("prepare.exit.txt"))==0 and z.read("tables.txt")==tables
        groups=json.loads(z.read("groups.json"))
    rest=[i for i in range(19480) if i not in (16992,16993)]
    assert groups==[[16992],[16993]]+[rest[i:i+64] for i in range(0,len(rest),64)]
    with archive("summary") as z:
        assert int(z.read("collect.exit.txt"))==0
        summary=json.loads(z.read("coverage.json"))
    assert summary["head"]==source and summary["source"]==index["census"]["head"]
    assert not summary["witnesses"] and not summary["pending"]
    assert len(summary["records"])==len(groups)==307
    for j,row in enumerate(summary["records"]):
        assert row["group"]==j and row["ids"]==groups[j]
        d=row["decision"]
        assert (d["status"],d["exit"],d["proof_exit"])==("UNSAT",20,0)
    (out/"tables.txt").write_bytes(tables)
    (out/"records.json").write_text(json.dumps(summary["records"])+"\n")
    print("307 groups, 19480 profiles")

def verify(name,cnf,proof):
    Path("current.cnf").write_bytes(cnf)
    Path("current.drat").write_bytes(proof)
    record(name,["solver/bin/drat-trim","current.cnf","current.drat","-t","900"])
    assert b"s VERIFIED" in (out/(name+".stdout")).read_bytes().splitlines()

def replay(part):
    sys.path.insert(0,str(here.parent/"issue16-four-small"))
    from profile_batch import encode,split_columns
    seq=Path("prep/tables.txt").read_text().splitlines()
    rows=json.loads(Path("prep/records.json").read_bytes())
    checked=[]
    for shard in (part,part+40):
        with archive(str(shard)) as z:
            assert z.read("checker-head.stdout").decode().strip()==checker
            assert int(z.read("solve.exit.txt"))==0
            assert json.loads(z.read("decisions.json"))==rows[shard::80]
            for r in rows[shard::80]:
                j=r["group"];d=r["decision"]
                label=f"case-{j}"
                def read(name):return z.read(label+"/"+name)
                assert int(read("solver.exit.txt"))==20 and int(read("verify.exit.txt"))==0
                assert b"s VERIFIED" in read("verify.stdout").splitlines()
                original=gzip.decompress(read("instance.cnf.gz"))
                proof=gzip.decompress(read("solver.drat.gz"))
                assert digest(original)==d["instance"]["sha256"] and digest(proof)==d["proof"]["sha256"]
                assert len(original)==d["instance"]["size"] and len(proof)==d["proof"]["size"]
                inputs=[split_columns(seq[i]) for i in r["ids"]]
                rebuilt=Path("rebuilt.cnf")
                encode(inputs,rebuilt)
                assert rebuilt.read_bytes()==original
                verify(label,original,proof)
                checked.append(r)
                print(j,len(inputs),digest(original),digest(proof),flush=True)
    (out/"checked.json").write_text(json.dumps(checked)+"\n")

def total():
    rows=json.loads(Path("prep/records.json").read_bytes())
    got=[]
    for i in range(40):
        part=Path("parts")/f"five-replay-{i}-{head}"
        assert (part/"head.txt").read_text().strip()==head
        assert int((part/"audit.exit.txt").read_text())==0
        for row in json.loads((part/"checked.json").read_bytes()):
            stem=part/("case-%d"%row["group"])
            assert int(stem.with_suffix(".exit.txt").read_text())==0
            assert b"s VERIFIED" in stem.with_suffix(".stdout").read_bytes().splitlines()
            got.append(row)
    assert sorted(got,key=lambda x:x["group"])==rows
    full=[i for row in got for i in row["ids"]]
    assert sorted(full)==list(range(19480))
    assert int(Path("independent/audit.exit.txt").read_text())==0
    assert int(Path("independent/core.exit.txt").read_text())==0
    assert b"s VERIFIED" in Path("independent/core.stdout").read_bytes().splitlines()
    hit=json.loads(Path("independent/maps.json").read_bytes())
    intersection=set(full).intersection(map(int,hit))
    delta=sorted(set(full)-intersection)
    assert len(hit)==len(intersection)==1237 and {16992,16993}<=intersection and len(delta)==18243
    data=dict(head=head,orders=source,census=index["census"]["head"],groups=len(got),
              coverage=len(full),intersection=sorted(intersection),orders_only=delta,core_only=[],uncovered=[])
    (out/"difference.json").write_text(json.dumps(data)+"\n")
    for f in ("independent/maps.json","independent/core.stdout","independent/core.exit.txt","prep/records.json","prep/tables.txt",here/"physical.json"):
        (out/Path(f).name).write_bytes(Path(f).read_bytes())
    print("307 proofs, 19480 profiles, 1237 shared, 18243 orders only, 0 uncovered")

if __name__=="__main__":
    if sys.argv[1]=="prepare":prepare()
    elif sys.argv[1]=="replay":replay(int(sys.argv[2]))
    else:
        assert sys.argv[1]=="total"
        total()
