"""Map exact search receipts to all three-word parameter rays by projection."""
import argparse
from collections import Counter
import json
from pathlib import Path

from q9_search import check_result, check_words, embedding, fmt, profile, project_words, records


def receipt_index(root):
    blocked, positive = {}, {}
    for path in sorted(root.rglob("queries.jsonl")):
        for i, entry in enumerate(records(path)):
            value = entry["result"]
            assert entry["id"] == i
            cols = profile(value["profile"])
            check_result(cols, value)
            source = {"file":path.relative_to(root).as_posix(), "id":i}
            if value["status"] == "SAT":
                positive.setdefault(cols, (value["words"], source))
            elif value["status"] == "UNSAT":
                core = profile(value["core"])
                blocked.setdefault(core, source)
    for path in sorted(root.rglob("packing.jsonl")):
        for i, entry in enumerate(records(path)):
            if entry["status"] == "UNSAT":
                blocked.setdefault(profile(entry["profile"]), {"file":path.relative_to(root).as_posix(),"id":i})
    # Keep an antichain; all original orientation and receipt IDs survive.
    minimal = {}
    for k in sorted(blocked,key=lambda x:(len(x),sum(map(sum,x)),x)):
        if not any(embedding(j,k) for j in minimal):
            minimal[k]=blocked[k]
    for k in positive:
        assert not any(embedding(j,k) for j in minimal), ("conflicting exact receipts",fmt(k))
    return minimal, positive


def classify(cols, blocked, positive):
    for k,src in blocked.items():
        match = embedding(k, cols)
        if match:
            rows, ids = match
            return dict(status="UNSAT",source=src,core=fmt(k),rows=list(rows),columns=list(ids))
    for k,(words,src) in positive.items():
        match = embedding(cols,k)
        if match:
            small = project_words(cols,words,*match)
            check_words(cols,small)
            return dict(status="SAT",source=src,words=small)
    return dict(status="UNKNOWN")


def summarize(rays, answers, maxt):
    totals=[]
    for t in range(maxt+1):
        active = [r for r in rays if r["first"]<=t]
        active_cores = {" ".join(r["core"]) for r in active if not r["forbidden"]}
        count = Counter(answers[k]["status"] for k in active_cores)
        orbits = Counter("UNSAT" if r["forbidden"] else answers[" ".join(r["core"])]["status"] for r in active)
        totals.append(dict(t=t,q=6+3*t,n=21+8*t,rank_orbits=len(active),orbits=orbits,
                           pending_after_pr18=len(active_cores),cores=count))
    return totals


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root",type=Path,required=True,help="raw hosted search ledgers")
    ap.add_argument("--rays",type=Path,required=True)
    ap.add_argument("--out",type=Path,required=True)
    ap.add_argument("--four",type=Path)
    args=ap.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    rays=list(records(args.rays))
    maxt=max(r["first"] for r in rays)
    blocked,pos=receipt_index(args.root)
    assert blocked
    answers={}
    active={" ".join(r["core"]) for r in rays if not r["forbidden"]}
    with (args.out/"coverage.jsonl").open("w",encoding="ascii") as f:
        for text in sorted(active):
            answer=classify(profile(text),blocked,pos)
            answers[text]=answer
            print(json.dumps(dict(profile=text,**answer),separators=(",",":")),file=f)
    totals=summarize(rays,answers,maxt)
    for t in range(maxt+1):
        at_t={" ".join(r["core"]) for r in rays if r["first"]<=t and not r["forbidden"]}
        unknown={k for k in at_t if answers[k]["status"]=="UNKNOWN"}
        (args.out/f"unknown-q{6+3*t}.txt").write_text("".join(s+"\n" for s in sorted(unknown)),encoding="ascii")
    if args.four:
        four=[]
        for text in args.four.read_text(encoding="ascii").splitlines():
            four.append(dict(profile=text,**classify(profile(text),blocked,pos)))
        (args.out/"four.jsonl").write_text("".join(json.dumps(a)+"\n" for a in four),encoding="ascii")
        (args.out/"unknown-four.txt").write_text("".join(a["profile"]+"\n" for a in four if a["status"]=="UNKNOWN"),encoding="ascii")
    summary=dict(obstructions=len(blocked),word_witnesses=len(pos),parameters=totals)
    (args.out/"summary.json").write_text(json.dumps(summary,indent=2)+"\n",encoding="ascii")
    print(json.dumps(summary))


if __name__=="__main__":
    main()
