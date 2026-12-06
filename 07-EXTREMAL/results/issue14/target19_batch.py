"""Prepare targeted q=19 motifs and run bounded SAT on a GitHub-hosted runner.

prepare recovers one traced ordered multiplicity profile for each join example.
solve tests real words for that profile; masks are left unconstrained. UNSAT is
local to a sampled multiplicity profile. UNKNOWN records the conflict budget.
"""
import argparse
from collections import Counter
from functools import cache
from hashlib import sha256
from importlib.metadata import version
from itertools import combinations
import json
from pathlib import Path
import subprocess

from q19_boards import FACES, P, key
from target19 import encode, decode_assignment


def dump(path, value):
    path.write_text(json.dumps(value,indent=2)+"\n",encoding="utf-8")


def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def fingerprint(value):
    return sha256(json.dumps(value,sort_keys=True,separators=(",",":")).encode()).hexdigest()


def prepare(args):
    args.out.mkdir(exist_ok=True,parents=True)
    trace_dir=args.out/"traces"
    trace_dir.mkdir(exist_ok=True)
    commands = []
    @cache
    def get(case,x,y):
        cmd=[str(args.board.resolve()),str(args.masks.resolve()),case,str(x),str(y)]
        completed = subprocess.run(cmd, capture_output=True)
        stdout = trace_dir/f"{case}-{x}-{y}.stdout"
        stderr = trace_dir/f"{case}-{x}-{y}.stderr"
        stdout.write_bytes(completed.stdout)
        stderr.write_bytes(completed.stderr)
        commands.append(dict(argv=cmd,exit=completed.returncode,sha256={
            stdout.name:sha256(completed.stdout).hexdigest(),stderr.name:sha256(completed.stderr).hexdigest()}))
        dump(trace_dir/"commands.json",commands)
        completed.check_returncode()
        return json.loads(completed.stdout)

    samples=[]
    for suite in read(args.join):
        high=suite["layout"]
        for index,target in enumerate(suite["passed"]):
            profile=list(high)
            cases=[]
            for face,b in zip(FACES,target["example_boards"],strict=True):
                e,x,y,z=b
                marked=[tuple(h[v] for v in face) for h in high]
                slack=(27-sum(P[tuple(sorted(v))] for v in marked))%3
                case=key(marked,slack,e)
                trace=get(case,x,y)
                assert trace["e"]==e and trace["slack"]==slack
                private=[]
                marked_in_trace=[]
                bits=0
                for code,mask,mark in trace["trace"]:
                    triple=tuple(map(int,str(code)))
                    assert not bits&mask
                    bits|=mask
                    if mark:
                        assert trace["marked"][mark-1]==str(code)
                        marked_in_trace.append(triple)
                    else:
                        private.append(triple)
                assert sorted(marked_in_trace)==sorted(marked)
                assert len(private)==e and tuple(map(sum,zip(*private)))==(x,y,z)
                for column in sorted(private):
                    profile.append([column[face.index(v)] if v in face else 0 for v in range(4)])
                cases.append(dict(case=case,x=x,y=y,z=z))
            assert len(profile)==target["letters"]
            lengths=list(map(sum,zip(*profile)))
            assert lengths==target["lengths"]
            degrees=target["edge_degrees"]
            assert all(n+3*d==37 for n,d in zip(lengths,degrees))
            assert sum(degrees)==2*(19-len(profile)) and max(degrees)<=1
            tag="-".join("".join(map(str,h))for h in high)+f"-{index}"
            sample=dict(id=tag,cases=cases,profile=profile,edge_degrees=degrees,
                        profile_sha256=fingerprint(profile))
            samples.append(sample)
            print(json.dumps(dict(id=tag,letters=len(profile),core_lengths=lengths)),flush=True)
    if not samples:
        raise ValueError("no passed samples")
    dump(args.out/"samples.json",samples)


def lcs(x,y):
    row=[0]*(len(y)+1)
    for a in x:
        prev=0
        for j,b in enumerate(y,1):
            old=row[j]
            row[j]=prev+1 if a==b else max(old,row[j-1])
            prev=old
    return row[-1]


def oracle(profile,solver_name,budget,need_words):
    from pysat.solvers import Solver
    formula,rows,order=encode(profile)
    with Solver(name=solver_name,bootstrap_with=formula.clauses) as solver:
        solver.conf_budget(budget)
        result=solver.solve_limited()
        evidence=dict(status={None:"UNKNOWN",True:"SAT",False:"UNSAT"}[result],
                      conflicts_limit=budget,stats=solver.accum_stats(),nvars=formula.variables,
                      clauses=len(formula.clauses),profile_sha256=fingerprint(profile))
        if result and need_words:
            evidence["words"]=decode_assignment(profile,rows,order,set(solver.get_model()))
    return evidence


def solve(args):
    args.out.mkdir(exist_ok=True,parents=True)
    if args.conflicts<=0 or args.face_conflicts<=0:
        raise ValueError("conflict limits must be positive")
    @cache
    def local(face_profile):
        return oracle([list(v) for v in face_profile],args.solver,args.face_conflicts,False)

    summary=[]
    for s in read(args.samples):
        if args.sample_id and s["id"]!=args.sample_id:
            continue
        p=s["profile"]
        if fingerprint(p)!=s["profile_sha256"]:
            raise ValueError("profile checksum mismatch")
        record=dict(id=s["id"],python_sat=version("python-sat"),solver=args.solver,
                    profile_sha256=s["profile_sha256"],faces=[])
        for face in FACES:
            reduced=tuple(sorted(tuple(v[i] for i in face)+(0,) for v in p if all(v[i] for i in face)))
            check=local(reduced)
            record["faces"].append(dict(face=face,**check))
            if check["status"]=="UNSAT":
                record["status"]="UNSAT via selected face profile"
                break
        else:
            main=oracle(p,args.solver,args.conflicts,True)
            record["core"]=main
            record["status"]=main["status"]
            if main["status"]=="SAT":
                words=[row.copy() for row in main["words"]]
                endpoints=[i for i,d in enumerate(s["edge_degrees"]) if d]
                if endpoints:
                    assert len(endpoints)==2 and len(p)==18
                    i,j=endpoints
                    words[i]=[18]*3+words[i]
                    words[j]+=[18]*3
                pair=[lcs(words[i],words[j]) for i,j in combinations(range(4),2)]
                assert len(words)==4 and all(len(row)==37 for row in words) and max(pair)<=3
                assert all(max(Counter(row).values())<=3 and min(row)>=0 and max(row)<19 for row in words)
                record["witness"]=dict(q=19,m=3,n=37,words=words,pair_lcs=pair)
        dump(args.out/(s["id"]+".json"),record)
        summary.append(dict(id=s["id"],status=record["status"]))
        print(json.dumps(summary[-1]),flush=True)
        if record["status"]=="SAT":
            break
    if not summary:
        raise ValueError("no selected sample")
    dump(args.out/"summary.json",summary)


if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    sub=ap.add_subparsers(dest="mode",required=True)
    prep=sub.add_parser("prepare")
    for opt in ["board","masks","join","out"]:
        prep.add_argument("--"+opt,type=Path,required=True)
    sat=sub.add_parser("solve")
    sat.add_argument("--samples",type=Path,required=True)
    sat.add_argument("--out",type=Path,required=True)
    sat.add_argument("--solver",choices=["m22","g4"],default="m22")
    sat.add_argument("--conflicts",type=int,default=20000)
    sat.add_argument("--face-conflicts",type=int,default=4000)
    sat.add_argument("--sample-id")
    args=ap.parse_args()
    (prepare if args.mode=="prepare" else solve)(args)
