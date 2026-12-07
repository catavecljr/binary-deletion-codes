"""Project the two six-high families to shared occurrence orders and verify all coverage maps."""
import argparse
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import combinations
import json
import os
from pathlib import Path
from zipfile import ZipFile

from reduction import configure, save

here=Path(__file__).resolve().parent
head=os.environ.get("GITHUB_SHA","")

def mask(col):
    return tuple(x>0 for x in col)

def load():
    path=here/"six-tail-census.zip"
    assert sha256(path.read_bytes()).hexdigest()=="840f6636235a97f79d08b5d778d203f82a4dced0dba23ac2b761a8297fbada4c"
    with ZipFile(path) as z:
        for line in z.read("SHA256SUMS").decode().splitlines():
            digest,member=line.split(maxsplit=1)
            assert sha256(z.read(member.removeprefix("./"))).hexdigest()==digest
        assert z.read("head.txt").decode().strip()=="44eb3a952e0328e41b659280d357043c4c347010" and int(z.read("census.exit.txt"))==0
        gs=json.loads(z.read("graphs.json"))
        plan=json.loads(z.read("plan.json"))
        assert plan["head"]==z.read("head.txt").decode().strip()
        tables=plan["tables"]
        all_rows=[json.loads(raw) for raw in z.read("all-tables.jsonl").splitlines()]
        assert [(r["graph"],r["profile"]) for r in tables]==[(r["graph"],r["profile"]) for r in all_rows if r["obstruction"] is None]
    graph_counts=Counter(r["graph"] for r in tables)
    assert len({g["graph"]["ordinal"] for g in gs})==len(gs)==40
    assert Counter(g["graph"]["special_count"] for g in gs)=={0:17,1:23}
    assert all(graph_counts[g["graph"]["ordinal"]]==g["stats"]["remaining"] for g in gs)
    groups=defaultdict(list)
    for i,r in enumerate(tables):
        cols=tuple(tuple(map(int,c)) for c in r["profile"].split())
        assert len(cols)==25 and tuple(map(sum,zip(*cols)))==(65,)*4
        order=sorted(range(25),key=lambda j:(mask(cols[j]),cols[j],j))
        aligned=[cols[j] for j in order]
        groups[r["graph"],tuple(map(mask,aligned))].append((i,aligned,order))
    assert len(groups)==60 and len(tables)==1374
    return tables,[rows for _,rows in sorted(groups.items())]

def common(rows):
    columns=[tuple(min(v) for v in zip(*col)) for col in zip(*(r[1] for r in rows))]
    return " ".join("".join(map(str,c)) for c in columns)

def covers(profile,rows,tables):
    small=[tuple(map(int,c)) for c in profile.split()]
    assert len(small)==25
    for i,aligned,order in rows:
        base=tables[i]["profile"].split()
        assert sorted(order)==list(range(25))
        for j,target in enumerate(order):
            assert aligned[j]==tuple(map(int,base[target]))
            assert all(x<=y for x,y in zip(small[j],aligned[j]))

def solve(index,tables,rows):
    from decide import quartet,verify
    from cross_witnesses import bit_lcs
    out=Path("evidence")
    decisions=[]
    owners={}
    closed={}
    witnesses={}
    def check(batch):
        profile=common(batch)
        covers(profile,batch,tables)
        if profile in owners:
            q=owners[profile]
            result=decisions[q]["decision"]
        else:
            q=len(decisions)
            result=quartet(profile,Path("solver/bin"),out/f"case-{q}",600)
            assert result["profile"]==profile
            if result["status"]=="UNSAT":
                assert (result["exit"],result["proof_exit"])==(20,0)
                assert b"s VERIFIED" in (out/f"case-{q}"/"verify.stdout").read_bytes()
            elif result["status"]=="SAT":
                words=result["words"]
                assert result["exit"]==10
                assert result["lcs"]==verify(profile,words)==[bit_lcs(a,b) for a,b in combinations(words,2)]
                assert max(result["lcs"])<=4
            else:
                assert result["status"]=="UNKNOWN"
            owners[profile]=q
            decisions.append(dict(query=q,profile=profile,decision=result))
        for i,aligned,order in batch:
            if result["status"]=="UNSAT":
                closed[i]=q
            elif result["status"]=="SAT" and profile==common([(i,aligned,order)]):
                words=[[order[j] for j in w] for w in result["words"]]
                assert all(len(w)==65 for w in words) and verify(tables[i]["profile"],words)==result["lcs"]
                witnesses[i]=dict(words=words,lcs=result["lcs"])
        return result["status"]
    if check(rows)!="UNSAT" and len(rows)>1 and not witnesses:
        # Stronger four-row projections for up to four disjoint consecutive blocks.
        # Each projected column occurrence can be deleted independently in every row.
        for start in range(0,len(rows),(len(rows)+3)//4):
            check(rows[start:start+(len(rows)+3)//4])
    rec=dict(head=head,group=index,members=[r[0] for r in rows],decisions=decisions,excluded=closed,witnesses=witnesses)
    save(out/"result.json",rec)
    print(json.dumps(dict(group=index,size=len(rows),queries=len(decisions),excluded=len(closed),witnesses=len(witnesses))))

def finish(tables,groups):
    from decide import verify
    excluded={}
    witnesses={}
    for group,rows in enumerate(groups):
        path=Path("briefs")/f"tail-brief-{group}-{head}"
        assert int((path/"solve.exit.txt").read_bytes())==0
        rec=json.loads((path/"result.json").read_bytes())
        assert rec["head"]==head and rec["group"]==group and rec["members"]==[r[0] for r in rows]
        for row in rows:
            i=row[0]
            if str(i) in rec["excluded"]:
                q=rec["excluded"][str(i)]
                d=rec["decisions"][q]
                assert d["query"]==q and (d["decision"]["status"],d["decision"]["exit"],d["decision"]["proof_exit"])==("UNSAT",20,0)
                covers(d["profile"],[row],tables)
                excluded[i]=[group,q,row[2]]
            if str(i) in rec["witnesses"]:
                w=rec["witnesses"][str(i)]
                assert i not in excluded and max(verify(tables[i]["profile"],w["words"]))<=4
                witnesses[i]=w
    open_rows=sorted(set(range(len(tables)))-set(excluded)-set(witnesses))
    save(Path("evidence/coverage.json"),dict(head=head,graphs=40,groups=len(groups),size=len(tables),excluded=excluded,witnesses=witnesses,open=open_rows))
    print(json.dumps(dict(size=len(tables),groups=len(groups),excluded=len(excluded),witnesses=len(witnesses),open=len(open_rows))))

if __name__=="__main__":
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("task",choices=["plan","solve","finish"])
    cli.add_argument("index",nargs="?",type=int)
    arg=cli.parse_args()
    configure(here.parent)
    tables,groups=load()
    if arg.task=="plan":
        for rows in groups:covers(common(rows),rows,tables)
        print(json.dumps(list(range(len(groups)))))
    elif arg.task=="solve":solve(arg.index,tables,groups[arg.index])
    else:finish(tables,groups)
