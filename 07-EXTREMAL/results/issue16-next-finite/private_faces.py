"""Plan necessary full-word restrictions and certify how many original tables each excludes."""
from collections import defaultdict
from functools import lru_cache
from itertools import permutations
from pathlib import Path
import json
import sys
from zipfile import ZipFile

HERE=Path(__file__).resolve().parent
RESULTS=HERE.parent
sys.path[:0]=[str(RESULTS/"issue16-four-remaining"),str(RESULTS/"issue16-four-remaining/low-six"),
              str(RESULTS/"issue16-four-coupled")]
from decide import quartet, verify
from match import columns, check_injection, Target
from sources import collect

BASE="0b22a89cce5069b48221b758e003f20e23e4a4b0"
NAMES=("12","14")
PURE="1144 1144 1144 1144 1144 1144 4420 4420 4430 4430 4440 4402 4402 4402 4403"


def fmt(table):
    return " ".join("".join(map(str,c)) for c in table)


@lru_cache(32000)
def canonical(s):
    return min(tuple(sorted(tuple(c[i] for i in p) for c in s)) for p in permutations(range(4)))


def plan():
    folder=Path("archives");folder.mkdir(exist_ok=True)
    name="finite-conclusions-"+BASE
    collect(name,dict(id=16034275232,sha256="54ecd93767e82e8a5d38511cbae5fd0220df61de958165b8d5b493a9dc81ceff"),
            folder,BASE,47758110496)
    with ZipFile(folder/(name+".zip")) as z:
        tables={q:z.read("remaining-"+q+".txt").decode().splitlines() for q in NAMES}
    assert [len(tables[q]) for q in NAMES]==[442,300]
    pure=json.loads((HERE/"h6-pure-twofaces.json").read_bytes())
    assert pure["profile"]==PURE and len({e["profile"] for e in pure["injections"]})==pure["full_spectra"]==48
    for e in pure["injections"]:
        full=columns(e["profile"])
        assert len(full)==25 and tuple(map(sum,zip(*full)))==(65,)*4
        check_injection(columns(PURE),full,e["rows"],e["columns"])
    jobs=[dict(profile=PURE,q=25,indices=[])]
    for q in NAMES:
        support=defaultdict(set)
        for i,line in enumerate(tables[q]):
            cols=columns(line)
            high=tuple(c for c in cols if min(c)>0)
            assert len(high)==4
            for r in range(4):
                face=[c for c in cols if c[r]==0 and sum(v>0 for v in c)==3]
                if face:
                    s=canonical(tuple(sorted(high+tuple(face))))
                    support[fmt(s)].add(i)
        remain=set(range(len(tables[q])))
        for _ in range(12):
            if not support:break
            s=max(support,key=lambda v:(len(support[v]&remain),len(support[v]),-len(v),v))
            group=support.pop(s)
            jobs.append(dict(profile=s,q=int(q),indices=sorted(group)))
            remain-=group
    assert len(jobs)==25
    Path("evidence/plan.json").write_text(json.dumps(dict(tables=tables,jobs=jobs))+"\n")
    print([(v["q"],len(v["indices"])) for v in jobs])


def solve(i):
    p=json.loads(Path("prep/plan.json").read_bytes())
    job=p["jobs"][i]; profile=job["profile"]
    if job["indices"]:
        for j in job["indices"]:
            t=columns(p["tables"][str(job["q"])][j]);small=columns(profile)
            hit=Target(t).embedding(small)
            assert hit
            check_injection(small,t,*hit)
    case=Path("evidence/case")
    r=quartet(profile,Path("solver/bin"),case,790)
    if r["status"]=="SAT":
        assert r["exit"]==10 and r["lcs"]==verify(profile,r["words"]) and max(r["lcs"])<=4
    elif r["status"]=="UNSAT":
        assert r["exit"]==20 and r["proof_exit"]==0 and b"s VERIFIED" in (case/"verify.stdout").read_bytes()
    else:assert r["status"]=="UNKNOWN"
    Path("evidence/judgment.json").write_text(json.dumps(dict(index=i,**job,decision=r))+"\n")
    print(r["status"],r["exit"])


def combine(head):
    data=json.loads(Path("prep/plan.json").read_bytes())
    excluded={q:set() for q in NAMES}; decisions=[]
    for i,expected in enumerate(data["jobs"]):
        f=Path("parts")/f"next-decision-{i}-{head}"
        assert (f/"head.txt").read_text().strip()==head
        r=json.loads((f/"judgment.json").read_bytes())
        assert r["index"]==i and all(r[k]==v for k,v in expected.items())
        d=r["decision"]; decisions.append(d["status"])
        if r["q"]!=25 and d["status"]=="UNSAT":
            small=columns(r["profile"]);q=str(r["q"])
            for j,table in enumerate(data["tables"][q]):
                target=columns(table);hit=Target(target).embedding(small)
                if hit:
                    check_injection(small,target,*hit)
                    excluded[q].add(j)
    figures={}
    for q,idx in excluded.items():
        left=[t for j,t in enumerate(data["tables"][q]) if j not in idx]
        Path("evidence",f"open-{q}.txt").write_text("".join(t+"\n" for t in left))
        figures[q]=dict(input=len(data["tables"][q]),new=len(idx),open=len(left))
    summary=dict(head=head,covered=figures,decisions=decisions,q25_projection=decisions[0])
    Path("evidence/coverage.json").write_text(json.dumps(summary)+"\n")
    print(json.dumps(summary))


if __name__=="__main__":
    if sys.argv[1]=="plan":plan()
    elif sys.argv[1]=="solve":solve(int(sys.argv[2]))
    else:combine(sys.argv[2])
