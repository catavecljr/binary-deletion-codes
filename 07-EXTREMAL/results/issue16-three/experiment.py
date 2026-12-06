"""Run exact or relaxed DIMACS cases and retain checked proofs and raw receipts."""
import argparse
import gzip
import hashlib
import json
from pathlib import Path
import subprocess
import sys

from endpoint_cnf import parse_cols, rank_cost


def execute(target, command, timeout):
    (target.with_suffix(".command.json")).write_text(json.dumps(command)+"\n")
    with target.with_suffix(".stdout").open("wb") as out, target.with_suffix(".stderr").open("wb") as err:
        try:
            result=subprocess.run(command,stdout=out,stderr=err,timeout=timeout).returncode
        except subprocess.TimeoutExpired:
            result=124
            err.write(b"\nouter experiment timeout\n")
    target.with_suffix(".exit.txt").write_text(str(result)+"\n")
    return result


def compress(path, keep):
    digest=hashlib.sha256()
    if keep:
        with path.open("rb") as src,gzip.open(str(path)+".gz","wb",compresslevel=2) as output:
            while chunk:=src.read(1<<20):
                digest.update(chunk)
                output.write(chunk)
    else:
        with path.open("rb") as src:
            while chunk:=src.read(1<<20):
                digest.update(chunk)
    size=path.stat().st_size
    path.unlink()
    return dict(sha256=digest.hexdigest(),size=size,archived=keep)


def directory_for(root,slack):
    folders=list(root.glob(f"cut-{slack}-*/cuts"))
    assert len(folders)==1
    return folders[0]


def solve(profile,mode,seconds,folder,bin_dir,catalog):
    folder.mkdir(parents=True)
    cnf=folder/"instance.cnf"
    proof=folder/"solver.drat"
    args=[sys.executable,"-B",str(Path(__file__).with_name("formula.py")),profile,mode,str(catalog),str(cnf)]
    assert execute(folder/"encode",args,300)==0
    record=json.loads((folder/"encode.stdout").read_text())
    cmd=[str((bin_dir/"cadical").resolve()),"-t",str(seconds),str(cnf),str(proof)]
    rc=execute(folder/"solver",cmd,seconds+12)
    record.update(exit=rc,status="UNKNOWN")
    if rc==20:
        assert "s UNSATISFIABLE" in (folder/"solver.stdout").read_text()
        verify=execute(folder/"verify",[str((bin_dir/"drat-trim").resolve()),str(cnf),str(proof),"-t","300"],310)
        record["proof_exit"]=verify
        if verify==0 and "s VERIFIED" in (folder/"verify.stdout").read_text():
            record["status"]="UNSAT"
    elif rc==10:
        assert "s SATISFIABLE" in (folder/"solver.stdout").read_text()
        if mode=="packing":
            record["status"]="PACKING"
        else:
            cmd=[sys.executable,"-B",str(Path(__file__).with_name("endpoint_cnf.py")),"--profile",profile,
                 "--model",str(folder/"solver.stdout")]
            assert execute(folder/"decode",cmd,30)==0
            witness=json.loads((folder/"decode.stdout").read_text())
            assert max(witness["lcs"])<=4
            record.update(status="SAT",words=witness["words"],lcs=witness["lcs"])
    elif rc not in (0,124):
        raise RuntimeError(f"unexpected solver exit {rc}")
    assert compress(cnf,True)["sha256"]==record["sha256"]
    if proof.exists():
        record["proof"]=compress(proof,rc==20)
    (folder/"result.json").write_text(json.dumps(record)+"\n")
    return record


def smoke(toolbin,out):
    out.mkdir(parents=True,exist_ok=True)
    cases=[("444 444",False),("441 414",True),("221 112 211",True)]
    for idx,(p,answer) in enumerate(cases):
        row=solve(p,"word",20,out/str(idx),toolbin,out)
        assert row["status"]==("SAT" if answer else "UNSAT"),row
    print("Three independent word-order fixtures passed, including a checked UNSAT proof.")


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--smoke",action="store_true")
    ap.add_argument("--task",type=int)
    ap.add_argument("--groups",type=int,default=12)
    ap.add_argument("--out",type=Path,required=True)
    ap.add_argument("--bin",type=Path,required=True)
    ap.add_argument("--cut-root",type=Path)
    ap.add_argument("--targets",type=Path)
    args=ap.parse_args()
    if args.smoke:
        return smoke(args.bin,args.out)
    targets=args.targets.read_text().splitlines()
    assert len(targets)==len(set(targets)) and 0<=args.task<args.groups
    args.out.mkdir(parents=True,exist_ok=True)
    with (args.out/"results.jsonl").open("w") as dest:
        for i in range(args.task,len(targets),args.groups):
            p=targets[i]
            slack=64-sum(map(rank_cost,parse_cols(p)))
            catalog=directory_for(args.cut_root,slack)
            results=[]
            for mode,seconds in (("packing",90),("word",90),("combined",180)):
                result=solve(p,mode,seconds,args.out/f"{i}-{mode}",args.bin,catalog)
                results.append(result)
                if result["status"] in ("SAT","UNSAT"):
                    break
            print(json.dumps(dict(target=i,profile=p,slack=slack,results=results)),file=dest,flush=True)
            print(i,slack,[r["status"] for r in results],flush=True)


if __name__=="__main__":
    main()
