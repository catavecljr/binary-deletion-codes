"""Rebuild the CNF for each inherited case and check its proof or actual words."""
import gzip
from hashlib import file_digest
import json
from pathlib import Path
import shutil
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

HERE=Path(__file__).resolve().parent
RESULTS=HERE.parent
sys.path[:0]=[str(RESULTS/s) for s in ("issue16-four-remaining","issue16-four-small","issue16-three","issue16-four-coupled")]
from sources import collect
from decide import verify
from experiment import execute
import formula
import four_orders
import profile_batch
import q21_partition


def archive(label,record):
    folder=Path("originals")/record["head"]
    folder.mkdir(parents=True,exist_ok=True)
    name=label+"-"+record["head"]
    collect(name,record,folder,record["head"],record["run"])
    return folder/(name+".zip")


def expected_profile(label):
    original=RESULTS/"issue16-four-remaining"
    i=int(label.rsplit("-",1)[1])
    if label.startswith("quartet-lift-"):
        return json.loads((original/"extension-groups.json").read_bytes())[i]["profiles"]
    if label.startswith("quartet-probe-"):
        return json.loads((original/"necessary-queries.json").read_bytes())[i]["profile"]
    if label.startswith("quartet-extra-"):
        from follow import PROBES
        if i < len(PROBES):
            return PROBES[i]
        begin=3*(i-len(PROBES))
        return (original/"q14n40-three-high-full.txt").read_text().splitlines()[begin:begin+3]


def replay(label,record):
    root=Path("evidence")/label
    root.mkdir()
    with ZipFile(archive(label,record)) as z, TemporaryDirectory() as tmp:
        fields=[f for f in ("case/result.json","case/decision.json") if f in z.namelist()]
        assert len(fields)==1
        r=json.loads(z.read(fields[0]))
        assert int(z.read("case/solver.exit.txt"))==r["exit"]
        path=Path(tmp)/"instance.cnf"
        expected=expected_profile(label)
        if label.startswith("quartet-anchor-"):
            i=int(label.rsplit("-",1)[1])
            rebuilt=q21_partition.encode(i,path)
            assert rebuilt["part"]==r["part"]==i
            assert json.loads(json.dumps(rebuilt["fixed"]))==r["fixed"] and list(rebuilt["residual"])==r["residual"]
        elif "profiles" in r:
            assert r["profiles"]==expected
            profile_batch.encode(list(map(four_orders.split_columns,r["profiles"])),path)
        elif len(r["profile"].split()[0])==4:
            assert r["profile"]==expected
            core=tuple(c for c in four_orders.split_columns(r["profile"]) if sum(x>0 for x in c)>=3)
            four_orders.write(core,path)
        else:
            if expected is not None:
                assert r["profile"]==expected
            else:
                survey=json.loads(z.read("judgment.json"))
                assert label==f"four-high-proof-{survey['q']}-{survey['index']}" and survey["profile"]==r["profile"]
            assert r["mode"]=="word"
            formula.write(r["profile"],"word",Path("."),path)
        with path.open("rb") as inp:
            digest=file_digest(inp,"sha256").hexdigest()
        assert digest == (r["sha256"] if "sha256" in r else r["instance"]["sha256"])
        if "case/instance.cnf.gz" in z.namelist():
            with z.open("case/instance.cnf.gz") as raw,gzip.open(raw) as inp:
                assert file_digest(inp,"sha256").hexdigest()==digest
        result=dict(label=label,head=record["head"],run=record["run"],archive=record["id"],
                    archive_sha256=record["sha256"],status=r["status"],exit=r["exit"],cnf=digest)
        result.update({k:r[k] for k in ("profile","profiles") if k in r})
        if r["status"]=="UNSAT":
            assert (r["exit"],r["proof_exit"],int(z.read("case/verify.exit.txt")))==(20,0,0)
            assert b"s VERIFIED" in z.read("case/verify.stdout")
            proof=Path(tmp)/"proof.drat"
            with z.open("case/solver.drat.gz") as compressed,gzip.open(compressed) as stream,proof.open("wb") as out:
                shutil.copyfileobj(stream,out)
            with proof.open("rb") as inp:
                actual=file_digest(inp,"sha256").hexdigest()
            assert actual==r["proof"]["sha256"]
            checker=str(Path("solver/bin/drat-trim").resolve())
            rc=execute(root/"recheck",[checker,str(path),str(proof),"-t","1200"],1220)
            assert rc==0 and b"s VERIFIED" in (root/"recheck.stdout").read_bytes()
            result.update(proof=actual,replay_exit=rc)
        elif r["status"]=="SAT":
            assert r["exit"]==10
            p=r.get("witness_profile",r.get("profile"))
            if "profiles" in r:assert p in r["profiles"]
            pairs=verify(p,r["words"])
            assert pairs==r["lcs"] and max(pairs)<=4
            result.update(profile=p,words=r["words"],lcs=pairs)
        elif r["status"]=="RELAXATION_SAT":
            assert label.startswith("quartet-anchor-") and r["exit"]==10
        else:
            assert r["status"]=="UNKNOWN"
        (root/"result.json").write_text(json.dumps(result)+"\n")
        print(json.dumps({k:v for k,v in result.items() if k!="words"}),flush=True)


if __name__=="__main__":
    scope,part=sys.argv[1],int(sys.argv[2])
    sources=json.loads((HERE/"originals.json").read_bytes())
    items=sorted((n,r) for n,r in sources.items() if r["role"]==scope)
    parts={"anchor":17,"order":12}[scope]
    assert len(items)=={"anchor":17,"order":38}[scope] and 0<=part<parts
    for name,r in items[part::parts]:
        replay(name,r)
