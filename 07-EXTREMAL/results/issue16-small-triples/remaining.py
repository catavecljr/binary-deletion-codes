"""Finish all surviving five- and seven-symbol equality cases on disjoint hosted shards."""
import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path
import sys

from combine import check_inventory, original_sha
from short_profiles import restore
from witnesses import verify

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/"issue16-three"))
from experiment import solve
from q9_search import embedding, profile, project_words

PARAMETERS = ((5,17,6),(7,23,100))
SHARDS = 12


def targets(root, head):
    rows = []
    for q,n,count in PARAMETERS:
        folder = root/f"small-profiles-{q}-{head}"
        check_inventory(folder,head)
        strings = (folder/"profiles"/f"unknown-{q}-{n}.txt").read_text().splitlines()
        assert len(strings)==count and strings==sorted(set(strings))
        full = defaultdict(list)
        for line in (folder/"profiles"/f"{q}-{n}.jsonl").read_text().splitlines():
            a = json.loads(line)
            if a["status"] == "UNKNOWN":
                full[a["canonical_dense"]].append(a["profile"])
        assert set(full) == set(strings)
        rows.extend((q,n,s,full[s]) for s in strings)
    return rows


def shard(args):
    cases = targets(args.inputs,args.head)
    args.out.mkdir(parents=True,exist_ok=True)
    with (args.out/"decisions.jsonl").open("w") as ledger:
        for j in range(args.part,len(cases),SHARDS):
            q,n,s,full = cases[j]
            path = args.out/f"case-{j}"
            row = solve(s,"word",180,path,args.binaries,Path("."))
            out = dict(index=j,q=q,n=n,core=s,status=row["status"],certificate=row)
            if row["status"]=="SAT":
                c = profile(full[0])
                dense = tuple(x for x in c if min(x))
                small = project_words(dense,row["words"],*embedding(dense,profile(s)))
                out["witness"] = verify(q,restore(c,small))
                assert out["witness"]["n"]==n
            elif row["status"]=="UNSAT":
                assert row["proof_exit"]==0
            print(json.dumps(out,separators=(",",":")),file=ledger,flush=True)
            print(j,q,n,row["status"],row["exit"],flush=True)


def combine(args):
    cases = targets(args.inputs,args.head)
    found = {}
    tally = defaultdict(Counter)
    first = {}
    for part in range(SHARDS):
        folder = args.shards/f"small-remaining-{part}-{args.head}"
        check_inventory(folder,args.head)
        records = [json.loads(x) for x in (folder/"raw/decisions.jsonl").read_text().splitlines()]
        assert [r["index"] for r in records] == list(range(part,len(cases),SHARDS))
        for row in records:
            j = row["index"]
            q,n,s,full = cases[j]
            assert (q,n,s)==(row["q"],row["n"],row["core"]) and j not in found
            found[j]=row
            cert=row["certificate"]
            path=folder/"raw"/f"case-{j}"
            assert cert["profile"]==s and cert["status"]==row["status"]
            assert original_sha(path/"instance.cnf.gz")==cert["sha256"]
            if row["status"]=="UNSAT":
                assert (cert["exit"],cert["proof_exit"])==(20,0)
                assert original_sha(path/"solver.drat.gz")==cert["proof"]["sha256"]
                assert "s VERIFIED" in (path/"verify.stdout").read_text()
            elif row["status"]=="SAT":
                assert cert["exit"]==10
                w=row["witness"]
                assert verify(q,w["words"])["intersections"]==[0,0,0] and w["n"]==n
                first.setdefault(q,w)
            tally[q][row["status"]]+=1
    assert len(found)==len(cases)
    summary=dict(counts=tally,witnesses=first,remaining=[j for j,r in found.items() if r["status"]=="UNKNOWN"])
    (args.out/"coverage.jsonl").write_text("".join(json.dumps(found[j])+"\n" for j in sorted(found)))
    (args.out/"conclusions.json").write_text(json.dumps(summary,indent=2)+"\n")
    print(json.dumps(summary),flush=True)
    assert tally=={5:{"UNSAT":6},7:{"UNSAT":100}} and not first and not summary["remaining"]


if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("action",choices=["shard","combine"])
    ap.add_argument("--head",required=True)
    ap.add_argument("--inputs",type=Path,required=True)
    ap.add_argument("--out",type=Path,required=True)
    ap.add_argument("--part",type=int,choices=range(SHARDS))
    ap.add_argument("--binaries",type=Path)
    ap.add_argument("--shards",type=Path)
    args=ap.parse_args()
    (shard if args.action=="shard" else combine)(args)
