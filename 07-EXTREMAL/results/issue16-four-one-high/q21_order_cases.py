"""Canonical q21 one-high spectra, shared projections and exact occurrence-order decisions."""
from collections import Counter
from hashlib import sha256
from itertools import combinations,permutations,product
from pathlib import Path
import argparse
import json
import os
import sys

here=Path(__file__).resolve().parent
def canonical(cols):
    return min(" ".join(sorted("".join(str(c[i]) for i in rows) for c in cols))
               for rows in permutations(range(len(cols[0]))))

def build_table(own,high,private):
    cols=[tuple(high)]
    for i,(d,parts) in enumerate(zip(own,private)):
        for r in parts:
            cols.append(tuple(0 if v==d else r if v==i else 4 for v in range(4)))
    return cols

def data(src):
    raw=src.read_bytes()
    assert sha256(raw).hexdigest()=="60c01df12bf1898c6987e0250ba3476a9ff47be41209e55731d1e835a320ec2a"
    full=Counter()
    probes=set()
    probes.add(canonical([(3,3,3)]+[(v,4,4) for v in (1,2,2,3,3)]))
    for case in map(json.loads,raw.splitlines()):
        own,high,local=(case[s] for s in ("own","high","local"))
        for parts in product(*local):
            table=build_table(own,high,parts)
            assert tuple(map(sum,zip(*table)))==(56,)*4
            full[canonical(table)]+=1
        floor=[[min(v) for v in zip(*opts)] for opts in local]
        probes.add(canonical(build_table(own,high,floor)))
        for i,(d,opts) in enumerate(zip(own,local)):
            other=[v for v in range(4) if v not in (i,d)]
            col=tuple(high[v] for v in (i,*other))
            for parts in opts:
                probes.add(canonical([col]+[(v,4,4) for v in parts]))
    assert sum(full.values())==168
    return sorted(probes),dict(sorted(full.items()))

def solve(p,tag,i):
    from decide import triple,quartet,verify
    from cross_witnesses import bit_lcs
    solver=Path("solver/bin")
    folder=Path("evidence/case")
    if len(p.split()[0])==3:r=triple(p,"word",800,folder,solver,Path("."))
    else:r=quartet(p,solver,folder,1200)
    status=r["status"]
    if status=="UNSAT":
        assert r["exit"]==20 and r["proof_exit"]==0 and b"s VERIFIED" in (folder/"verify.stdout").read_bytes()
    elif status=="SAT":
        assert r["exit"]==10
        rows=[[ord(x)-48 for x in w] if isinstance(w,str) else w for w in r["words"]]
        assert verify(p,rows)==r["lcs"]==[bit_lcs(a,b) for a,b in combinations(rows,2)] and max(r["lcs"])<=4
        if tag=="full":assert len(rows)==4 and all(len(w)==56 for w in rows)
    else:assert status=="UNKNOWN"
    result=dict(tag=tag,index=i,head=os.environ["GITHUB_SHA"],profile=p,decision=r)
    Path("evidence/report.json").write_text(json.dumps(result)+"\n")
    print(json.dumps(dict(tag=tag,index=i,status=status,exit=r["exit"],proof_exit=r.get("proof_exit"))))

def audit(full,probes,reports,stage):
    from match import columns,Target,check_injection
    rows=[]
    for file in sorted(reports.glob("*/report.json")):
        x=json.loads(file.read_bytes())
        assert x["head"]==os.environ["GITHUB_SHA"]
        expected=probes if x["tag"]=="probe" else list(full)
        assert x["profile"]==expected[x["index"]]
        rows.append(x)
    assert sorted(x["index"] for x in rows if x["tag"]=="probe")==list(range(len(probes)))
    remaining=[]
    hits=[]
    witnesses=[]
    for i,(p,count) in enumerate(full.items()):
        big=columns(p)
        target=Target(big)
        for x in rows:
            r=x["decision"]
            if r["status"]=="SAT" and p==x["profile"]:
                witnesses.append(dict(index=i,profile=p,words=r["words"],lcs=r["lcs"]))
                break
            if r["status"]!="UNSAT":continue
            sm=columns(x["profile"])
            match=target.embedding(sm)
            if match:
                check_injection(sm,big,*match)
                hits.append(dict(index=i,choices=count,tag=x["tag"],query=x["index"],rows=match[0],letters=match[1]))
                break
        else:remaining.append(i)
    out=dict(stage=stage,head=os.environ["GITHUB_SHA"],canonical=len(full),raw=sum(full.values()),
             exclusions=hits,open=remaining,witnesses=witnesses)
    Path("evidence/coverage.json").write_text(json.dumps(out)+"\n")
    return remaining

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("mode",choices=["plan","probe","full","filter","finish"])
    p.add_argument("--source",type=Path,default=here/"q21-order-input.jsonl")
    p.add_argument("--results",type=Path,default=here.parent)
    p.add_argument("--index",type=int)
    a=p.parse_args()
    sys.path[:0]=[str(a.results/"issue16-four-remaining"),str(a.results/"issue16-four-remaining/h6-next")]
    probes,full=data(a.source)
    if a.mode in ("probe","full"):
        solve((probes if a.mode=="probe" else list(full))[a.index],a.mode,a.index)
    elif a.mode=="plan":
        print(json.dumps(list(range(len(probes)))))
    else:print(json.dumps(audit(full,probes,Path("briefs"),a.mode)))
