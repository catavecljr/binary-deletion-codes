"""Complementary exact search partitions of the remaining q=9 cores."""
import argparse
from collections import Counter
import json
from pathlib import Path
import subprocess
from types import SimpleNamespace
from q9_search import check_words,profile,records,verify

PARTS=8
GROUPS=3


def slack(cols):
    total=0
    for col in cols:
        x,y,z=sorted(col)
        total+=x*y if x+y+z>8 else y+2*x-2
    return 64-total


def new_targets(stage):
    return (stage/"baseline/unknown-q9.txt").read_text().splitlines()


def prepare(stage):
    targets=new_targets(stage)
    assert len(targets)==len(set(targets))
    for s in range(5):
        chosen=[t for t in targets if slack(profile(t))==s]
        kinds=sorted({"".join(map(str,sorted(c,reverse=True))) for t in chosen for c in profile(t)})
        (stage/f"targets-{s}.txt").write_text("".join(t+"\n" for t in chosen))
        (stage/f"types-{s}.txt").write_text(" ".join(kinds)+"\n")
    print(json.dumps(dict(targets=len(targets),slack=Counter(slack(profile(t)) for t in targets))))


def cut_decisions(stage,cut_root,head):
    out={}
    for s in range(5):
        folder=cut_root/f"cut-{s}-{head}"
        expected=(stage/f"targets-{s}.txt").read_text().splitlines()
        rows=list(records(folder/"packing.jsonl"))
        assert [x["profile"] for x in rows]==expected
        for r in rows:
            assert r["slack"]==s and r["status"] in ("SAT","UNKNOWN","UNSAT")
            out[r["profile"]]=r["status"]
    assert set(out)==set(new_targets(stage))
    return out


def run(stage,cut_root,head,task,out,solver,budget):
    assert 0<=task<PARTS*GROUPS
    decisions=cut_decisions(stage,cut_root,head)
    targets=new_targets(stage)
    matches=[(j,s) for j,s in enumerate(targets) if j%GROUPS==task//PARTS and decisions[s]!="UNSAT"]
    with (out/"pieces.jsonl").open("w") as dest:
        for slack_value in range(5):
            rows=[(j,s) for j,s in matches if slack(profile(s))==slack_value]
            if not rows:
                continue
            k=task%PARTS
            command=[str(solver.resolve()),str(budget),"--catalog",str(cut_root/f"cut-{slack_value}-{head}"/"tight.txt"),
                     "--ordered-labels","--part",str(k),"--parts",str(PARTS)]
            path=out/f"anchor-{slack_value}"
            path.with_suffix(".command.json").write_text(json.dumps(command)+"\n")
            source="".join(s+"\n" for _,s in rows)
            path.with_suffix(".stdin").write_text(source)
            with path.with_suffix(".stdout").open("w") as stdout,path.with_suffix(".stderr").open("w") as stderr:
                proc=subprocess.run(command,input=source,text=True,stdout=stdout,stderr=stderr)
            path.with_suffix(".exit.txt").write_text(str(proc.returncode)+"\n")
            assert proc.returncode==0
            answers=list(records(path.with_suffix(".stdout")))
            assert len(answers)==len(rows)
            for (j,s),ans in zip(rows,answers):
                assert (ans["profile"],ans["part"],ans["parts"])==(s,k,PARTS)
                assert ans["status"] in ("SAT","UNKNOWN","PIECE_UNSAT")
                assert "core" not in ans
                if ans["status"]=="SAT":
                    check_words(profile(s),ans["words"])
                print(json.dumps(dict(target=j,task=task,result=ans),separators=(",",":")),file=dest,flush=True)
    print(json.dumps(dict(task=task,profiles=len(matches),budget=budget)))


def combine(stage,cut_root,current,head,out):
    from check_shards import inventory
    inventory(stage,head)
    cuts=cut_decisions(stage,cut_root,head)
    targets=new_targets(stage)
    pools={s:{} for s in targets if cuts[s]!="UNSAT"}
    extra=[("four","four",(Path(__file__).parent/"necessary84.txt").read_text().splitlines()),
           ("twelve","q12",(stage/"baseline/unknown-q12.txt").read_text().splitlines()[:384]),
           ("tail","larger",(stage/"baseline/unknown-q36.txt").read_text().splitlines()[:384])]
    for s in range(5):
        inventory(cut_root/f"cut-{s}-{head}",head)
    for task in range(PARTS*GROUPS):
        folder=current/f"core-{task}-{head}"
        inventory(folder,head)
        for decision,src,expected in extra:
            lines=(folder/f"{src}.stdout").read_text().splitlines()
            assert lines==expected[task::PARTS*GROUPS]
            verify(SimpleNamespace(out=folder/decision,stop_at_witness=False),[profile(x) for x in lines])
        seen=set()
        for rec in records(folder/"pieces.jsonl"):
            j=rec["target"]
            ans=rec["result"]
            assert 0<=j<len(targets) and targets[j]==ans["profile"] and j not in seen
            assert task==rec["task"] and j%GROUPS==task//PARTS and cuts[targets[j]]!="UNSAT"
            assert (ans["part"],ans["parts"])==(task%PARTS,PARTS)
            assert ans["status"] in {"UNKNOWN","SAT","PIECE_UNSAT"}
            if ans["status"]=="SAT":
                check_words(profile(targets[j]),ans["words"])
            pools[targets[j]][task%PARTS]=ans
            seen.add(j)
        assert seen=={j for j,s in enumerate(targets) if j%GROUPS==task//PARTS and s in pools}
    counts=Counter()
    out.mkdir(exist_ok=True,parents=True)
    with (out/"queries.jsonl").open("w") as ledger,(out/"partition-coverage.jsonl").open("w") as trace:
        proofs=0
        for s,pieces in pools.items():
            assert set(pieces)==set(range(PARTS))
            statuses=[pieces[k]["status"] for k in range(PARTS)]
            result=dict(profile=s,nodes=sum(v["nodes"] for v in pieces.values()),plain=False)
            if "SAT" in statuses:
                result.update(status="SAT",words=pieces[statuses.index("SAT")]["words"])
            elif set(statuses)=={"PIECE_UNSAT"}:
                result.update(status="UNSAT",core=s,core_indices=list(range(len(profile(s)))))
            else:
                result.update(status="UNKNOWN")
            print(json.dumps(dict(profile=s,status=result["status"],parts=statuses)),file=trace)
            counts[result["status"]]+=1
            if result["status"]!="UNKNOWN":
                print(json.dumps(dict(id=proofs,stage="complete-partition",result=result)),file=ledger)
                proofs+=1
    print(json.dumps(dict(exact_word_search=counts,rank_excluded=len(targets)-len(pools))))


if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("mode",choices=("prepare","search","combine"))
    ap.add_argument("--stage",type=Path,required=True)
    ap.add_argument("--cuts",type=Path)
    ap.add_argument("--current",type=Path)
    ap.add_argument("--head")
    ap.add_argument("--task",type=int)
    ap.add_argument("--out",type=Path)
    ap.add_argument("--solver",type=Path)
    ap.add_argument("--budget",type=int,default=1200000000)
    args=ap.parse_args()
    if args.mode=="prepare":
        prepare(args.stage)
    elif args.mode=="search":
        run(args.stage,args.cuts,args.head,args.task,args.out,args.solver,args.budget)
    else:
        combine(args.stage,args.cuts,args.current,args.head,args.out)
