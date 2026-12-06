"""Choose necessary common ternary profiles; keep explicit injections into every excluded table."""
from collections import Counter, defaultdict
from itertools import combinations, permutations
import json
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
sys.path[:0]=[str(HERE.parent/"issue16-four-small"),str(HERE.parent/"issue16-four-remaining")]
from charge_lp import rank
from decide import triple,verify


def read(path):
    return json.loads(path.read_bytes())


def columns(text):
    return [tuple(map(int,c)) for c in text.split()]


def representative(rows, labelled):
    best=None
    for perm in permutations(range(3)):
        ordered=sorted((tuple(c[i] for i in perm),j) for j,c in labelled)
        item=(" ".join("".join(map(str,c)) for c,j in ordered),
              tuple(rows[i] for i in perm),tuple(j for c,j in ordered))
        if best is None or item<best:best=item
    return best


def candidates(profile):
    tab=columns(profile)
    result={}
    for face in combinations(range(4),3):
        dense=[(j,tuple(c[i] for i in face)) for j,c in enumerate(tab) if all(c[i] for i in face)]
        dense.sort(key=lambda pair:(-rank(pair[1]),-sum(pair[1]),tuple(sorted(pair[1])),pair[0]))
        for size in sorted({len(dense),5,6,7,8}):
            if not 4<=size<=len(dense):continue
            chosen=dense[:size]
            if sum(rank(c) for j,c in chosen)<40:continue
            name,rows,labels=representative(face,chosen)
            result[name]=(rows,labels)
    return result


def plan(q):
    dest=Path("evidence")
    tables=(dest/"all-tables.txt").read_text().splitlines()
    ref=read(dest/"summary.json")
    assert ref["q"]==q and ref["counts"]["tables"]==len(tables)
    possible=defaultdict(dict)
    for i, table in enumerate(tables):
        for name,match in candidates(table).items():
            possible[name][i]=match
    residue=set(range(len(tables)))
    chosen=[]
    for _ in range(8):
        if not possible:break
        def priority(name):
            rows=columns(name)
            return (len(residue.intersection(possible[name])),sum(map(rank,rows)),-len(rows),name)
        name=max(possible,key=priority)
        if not residue.intersection(possible[name]):break
        matches=possible.pop(name)
        chosen.append(dict(profile=name,targets=sorted(matches),injections=matches))
        residue.difference_update(matches)
    (dest/"plan.json").write_text(json.dumps(dict(q=q,table_hash=ref["table_hash"],targets=chosen,
                                                 unrepresented=sorted(residue)))+"\n")
    print(json.dumps(dict(q=q,tables=len(tables),target_sizes=[len(item["targets"]) for item in chosen],
                          outside=len(residue))))


def probe(q,idx):
    root=Path("evidence")
    p=read(Path("census/plan.json"))
    assert p["q"]==q
    if idx>=len(p["targets"]):
        result=dict(status="EMPTY")
    else:
        target=p["targets"][idx]["profile"]
        result=triple(target,"word",850,root/"case",Path("solver/bin"),Path("."))
        if result["status"]=="UNSAT":
            assert (result["exit"],result["proof_exit"])==(20,0) and "s VERIFIED" in (root/"case/verify.stdout").read_text()
        elif result["status"]=="SAT":
            assert verify(target,result["words"])==result["lcs"] and max(result["lcs"])<=4
        else:assert result["status"]=="UNKNOWN"
    data={k:result[k] for k in ("profile","status","exit","proof_exit","proof","sha256","words","lcs") if k in result}
    (root/"judgment.json").write_text(json.dumps(dict(q=q,index=idx,table_hash=p["table_hash"],**data))+"\n")
    print(json.dumps(data))


def audit(q,head):
    archive=Path("census")
    p=read(archive/"plan.json")
    tables=(archive/"all-tables.txt").read_text().splitlines()
    assert (archive/"head.txt").read_text().strip()==head
    assert p["q"]==q and p["table_hash"]==read(archive/"summary.json")["table_hash"]
    eliminated=set()
    counts=Counter()
    for i in range(8):
        path=Path("parts")/f"four-high-decision-{q}-{i}-{head}"
        assert (path/"head.txt").read_text().strip()==head and int((path/"query.exit.txt").read_text())==0
        r=read(path/"judgment.json")
        assert (r["q"],r["index"],r["table_hash"])==(q,i,p["table_hash"])
        counts[r["status"]]+=1
        if i>=len(p["targets"]):
            assert r["status"]=="EMPTY"
            continue
        item=p["targets"][i]
        assert item["profile"]==r["profile"]
        small=columns(r["profile"])
        assert set(map(str,item["targets"]))==set(item["injections"])
        for j in item["targets"]:
            rows,labels=item["injections"][str(j)]
            big=columns(tables[j])
            assert len(set(rows))==len(rows)==3 and all(0<=s<4 for s in rows)
            assert len(labels)==len(set(labels))==len(small) and all(0<=t<len(big) for t in labels)
            assert all(c[k]<=big[t][s] for c,t in zip(small,labels) for k,s in enumerate(rows))
        if r["status"]=="UNSAT":
            assert r["exit"]==20 and r["proof_exit"]==0
            eliminated.update(item["targets"])
    left=[t for i,t in enumerate(tables) if i not in eliminated]
    Path("evidence/remaining.txt").write_text("".join(t+"\n" for t in left))
    result=dict(q=q,head=head,tables=len(tables),unsat_covered=len(eliminated),remaining=len(left),
                status=counts,table_hash=p["table_hash"])
    Path("evidence/survey.json").write_text(json.dumps(result)+"\n")
    print(json.dumps(result))


if __name__=="__main__":
    cmd,q,*extra=sys.argv[1:]
    if cmd=="plan":plan(int(q))
    elif cmd=="probe":probe(int(q),int(extra[0]))
    elif cmd=="audit":audit(int(q),extra[0])
    else:raise ValueError(cmd)
