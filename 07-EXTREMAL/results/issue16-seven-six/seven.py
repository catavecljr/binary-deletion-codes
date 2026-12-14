"""Decide all length-21 seven-letter spectra with exactly six universally supported symbols."""
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import sys
from zipfile import ZipFile

here=Path(__file__).resolve().parent
res=here.parent
out=Path("evidence")
sys.path[:0]=[str(res/"issue16-seven-padding"),str(res/"issue16-eight-nine"),str(res/"issue16-four-small")]
from read import source
from eight_nine import source as checked_zip,tools

def prepare():
    source()
    by={6:[]};hist=Counter()
    with Path("tables.txt").open("rb") as f:
        for line in f:
            h=sum(48 not in token for token in line.split());hist[h]+=1
            if h in by:by[h].append(line.decode().strip())
    assert sum(hist.values())==6822584 and hist[0]+hist[1]+hist[2]==0
    assert (hist[3],hist[4])==(2161,62425)
    assert hist[5]==662462 and hist[7]==3395845
    seq=by[6];assert len(set(seq))==len(seq)==2699691
    (out/"tables.txt").write_text("".join(s+"\n" for s in seq))
    with checked_zip("obstructions.zip","614433be79c44e9b7cf52e455fcb69c2ad39c5f2d9cc8c2a10c2935d8951f8ca","44eb3a952e0328e41b659280d357043c4c347010") as z:
        cores=[r for r in json.loads(z.read("cores.json")) if len(r["profile"].split())<=7]
    (out/"cores.txt").write_text("".join(r["profile"]+"\n" for r in cores))
    (out/"sources.json").write_text(json.dumps(cores)+"\n")
    print(json.dumps(hist))

def qualify():
    seq=(out/"tables.txt").read_text().splitlines()
    obs=[s.split() for s in (out/"cores.txt").read_text().splitlines()]
    hits={}
    for l in (out/"embed.stdout").read_text().splitlines():
        ii,j,perm,*labels=l.split()
        i=int(ii);cols=seq[i].split();cs=obs[int(j)]
        p=list(map(int,perm));dest=list(map(int,labels))
        assert len(set(p))==len(p)==len(cs[0]) and all(0<=x<4 for x in p)
        assert len(set(dest))==len(dest)==len(cs) and all(0<=x<7 for x in dest)
        assert all(c[v]<=cols[d][row] for c,d in zip(cs,dest) for v,row in enumerate(p))
        assert 0<=i<len(seq) and 0<=int(j)<len(obs) and i not in hits;hits[i]=[int(j),p,dest]
    live=[i for i in range(len(seq)) if i not in hits]
    # Keep input order and group only the nonembedded tables.
    groups=[]
    groups.extend([live[i:i+768] for i in range(0,len(live),768)])
    assert sorted(list(hits)+[i for g in groups for i in g])==list(range(2699691))
    (out/"maps.json").write_text(json.dumps(hits)+"\n")
    (out/"groups.json").write_text(json.dumps(groups)+"\n");print(len(groups))

def orders(i):
    from eight_nine import tools
    solve,check=tools()
    seq=Path("prep/tables.txt").read_text().splitlines()
    groups=json.loads(Path("prep/groups.json").read_bytes());items=[]
    import time
    start=time.monotonic()
    for j in range(i,len(groups),128):
        ids=groups[j];block=[seq[t] for t in ids]
        if time.monotonic()-start>11700:
            items.append(dict(group=j,ids=ids,decision=dict(status="UNSTARTED")))
            continue
        d=solve(block,Path("solver/bin"),out/f"group-{j}",300)
        assert d.pop("profiles")==block
        if d["status"]=="SAT":
            assert d["exit"]==10 and d["witness_profile"] in block
            w=check(d["witness_profile"],d["words"],d["lcs"]);assert all(len(a)==21 for a in w)
        elif d["status"]=="UNSAT":
            assert (d["exit"],d["proof_exit"])==(20,0) and "s VERIFIED" in (out/f"group-{j}/verify.stdout").read_text().splitlines()
        else:assert d["status"]=="UNKNOWN"
        items.append(dict(group=j,ids=ids,decision=d))
    (out/"decisions.json").write_text(json.dumps(items)+"\n")

def collect():
    from eight_nine import tools
    _,check=tools()
    seq=Path("prep/tables.txt").read_text().splitlines()
    groups=json.loads(Path("prep/groups.json").read_bytes())
    coverage={6:Counter()}
    hits=set(map(int,json.loads(Path("prep/maps.json").read_bytes())))
    coverage[6]["embedded"]=len(hits)
    assert sorted([*hits]+[j for g in groups for j in g])==list(range(2699691))
    seen=set();pending=[];examples=[]
    for i in range(128):
        p,=Path("briefs").glob(f"sevsix-brief-{i}-1bdb1f7225e596974871415ccfc720334fa2f866/decisions.json")
        assert (p.parent/"head.txt").read_bytes()==Path("prep/head.txt").read_bytes() and int((p.parent/"solve.exit.txt").read_bytes())==0
        for r in json.loads(p.read_bytes()):
            j=r["group"];ids=r["ids"];d=r["decision"]
            if d["status"]=="UNSAT":
                assert (d["exit"],d["proof_exit"])==(20,0) and d["proof"]["archived"] and d["instance"]["archived"]
            assert j not in seen and j%128==i and ids==groups[j];seen.add(j)
            h=6
            coverage[h][d["status"]]+=len(ids)
            if d["status"]!="UNSAT":pending.append(dict(group=j,high=h,ids=ids,status=d["status"]))
            if d["status"]=="SAT":
                assert d["witness_profile"] in [seq[k] for k in ids]
                w=check(d["witness_profile"],d["words"],d["lcs"])
                assert len(w)==4 and all(len(a)==21 for a in w)
                examples.append(dict(words=w,lcs=d["lcs"],profile=d["witness_profile"]))
    assert len(seen)==len(groups) and sum(coverage[6].values())==len(seq)==2699691
    src=res/"issue16-four-certificates/support3-more.jsonl"
    r,=[r for r in map(json.loads,src.read_bytes().splitlines()) if r.get("q")==7 and r.get("n")==20 and r.get("words")]
    w=r["words"];assert not set.intersection(*map(set,w)) and len(set.union(*map(set,w)))==7
    from itertools import combinations
    from bisect import bisect_left
    pair=[]
    for a,b in combinations(w,2):
        ends=[]
        for x in a:
            for j in reversed(range(len(b))):
                if b[j]==x:
                    k=bisect_left(ends,j)
                    if k==len(ends):ends.append(j)
                    else:ends[k]=j
        pair.append(len(ends))
    assert all(len(a)==20 and max(Counter(a).values())<=4 for a in w) and max(pair)<=4
    d=dict(coverage=coverage,groups=len(groups),unexcluded=pending,witnesses=examples,lower=dict(words=w,lcs=pair,high=len(set.intersection(*map(set,w)))))
    d.update(source="1bdb1f7225e596974871415ccfc720334fa2f866",head=(out/"head.txt").read_text().strip(),table_sha256=sha256(Path("prep/tables.txt").read_bytes()).hexdigest(),group_sha256=sha256(Path("prep/groups.json").read_bytes()).hexdigest())
    (out/"result.json").write_text(json.dumps(d)+"\n");print(json.dumps(coverage))

if __name__=="__main__":
    mode=sys.argv[1]
    if mode=="prepare":prepare()
    elif mode=="qualify":qualify()
    elif mode=="orders":orders(int(sys.argv[2]))
    else:
        assert mode=="collect"
        collect()
