"""Regenerate the 35 size tests, the 13 spectrum censuses and the single physical CNF."""
from hashlib import file_digest
import gzip
import json
import os
from pathlib import Path
import subprocess
import sys
from zipfile import ZipFile
import shutil

here=Path(__file__).resolve().parent
out=Path("evidence").resolve()
source="a71e8c010c9f53d1771e4d27ccf297f1fa4a22ec"
res=here.parent
sys.path[:0]=[str(res/p) for p in ("issue16-four-coupled","issue16-four-high-open","issue16-four-small","issue16-three")]
from sources import collect
from cap_verify import members
from profile_batch import encode,split_columns
from experiment import execute
from spectra import cases

def check():
    report={}
    expected=set(cases());seen=set();lines=set()
    for stage,name,n in (("coarse","census.py",35),("exact","spectra.py",13)):
        totals=[]
        for i in range(n):
            p=out/f"{stage}-{i}";p.mkdir();(p/"evidence").mkdir()
            args=[sys.executable,"-B",str(here/name),str(i)]
            (p/"command.json").write_text(json.dumps(args)+"\n")
            with (p/"stdout").open("wb") as a,(p/"stderr").open("wb") as b:rc=subprocess.run(args,cwd=p,stdout=a,stderr=b).returncode
            (p/"exit.txt").write_text(str(rc)+"\n");assert rc==0
            r=json.loads((p/"evidence/result.json").read_bytes())
            if stage=="coarse":
                seen.update(r["surviving"]);totals.append(r["sizes"])
            else:
                assert r["size"] in expected
                v=(p/"evidence/tables.txt").read_text().splitlines()
                assert len(v)==r["count"];lines.update(v);totals.append(len(v))
        report[stage]=totals
        if stage=="coarse":assert seen==expected and sum(totals)==134
    assert len(lines)==37 and sum(report["exact"])==37
    seq=sorted(lines);(out/"tables.txt").write_text("".join(s+"\n" for s in seq))
    path=out/"original.cnf";encode(list(map(split_columns,seq)),path)
    dh="243164ad319abc956cea8e5603e8a043fa7695dfa0cba42c13f4f165fdfcaf24"
    ph="4eac3078d0d233b9f86551febdaea2ad4bfa71af40b1cf41fd18ee6c016e94b6"
    with path.open("rb") as f:assert file_digest(f,"sha256").hexdigest()==dh
    a=Path("archives");a.mkdir(exist_ok=True)
    name="caporder-0-"+source
    collect(name,dict(id=16063961639,sha256="9df804bfec944a0327b22807f895de45a9030efc8f938def43266c549c6761d2"),a,source,47828114891)
    with ZipFile(a/(name+".zip")) as z:
        members(z)
        assert (int(z.read("group-0/solver.exit.txt")),int(z.read("group-0/verify.exit.txt")))==(20,0)
        assert b"s VERIFIED" in z.read("group-0/verify.stdout").splitlines()
        with z.open("group-0/instance.cnf.gz") as compressed,gzip.GzipFile(fileobj=compressed) as f,path.open("rb") as g:
            while True:
                part=f.read(65536);assert part==g.read(65536)
                if not part:break
        with z.open("group-0/solver.drat.gz") as compressed,gzip.GzipFile(fileobj=compressed) as f,(out/"physical.drat").open("wb") as g:shutil.copyfileobj(f,g)
    with (out/"physical.drat").open("rb") as f:assert file_digest(f,"sha256").hexdigest()==ph
    rc=execute(out/"replay",[str(Path("solver/bin/drat-trim").resolve()),str(path),str(out/"physical.drat"),"-t","900"],930)
    assert rc==0 and "s VERIFIED" in (out/"replay.stdout").read_text().splitlines()
    report.update(head=os.environ["GITHUB_SHA"],sizes=len(seen),tables=len(lines),cnf=dh,proof=ph,source_solver=20,replay=rc)
    (out/"one-cap.json").write_text(json.dumps(report)+"\n")
    print(json.dumps(report))

if __name__=="__main__":check()
