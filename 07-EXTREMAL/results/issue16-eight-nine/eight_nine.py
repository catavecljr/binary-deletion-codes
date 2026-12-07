"""Apply the accepted seven-letter upper bound and explicit order obstructions, then test every residual spectrum."""
from collections import Counter
from hashlib import sha256
from itertools import combinations
import json
import os
from pathlib import Path
import sys
from zipfile import ZipFile

here=Path(__file__).resolve().parent
out=Path("evidence")
head=os.environ["GITHUB_SHA"]
old="f1cedd1a5ae236820d8fe928e06b39816d64cd31"
spec={8:(25,83768,2592,"af127240635f5c363491fd930645d223cef48dd211cdc75f94cd86b02ed358d0"),
      9:(28,28899,2160,"8d6c47c1eefbeb030f5858962eff888770c0d4b397fbd9f7300e6d8b91b78e5b")}

def source(name,digest,expected):
    p=here/name
    assert sha256(p.read_bytes()).hexdigest()==digest
    z=ZipFile(p)
    assert z.read("head.txt").decode().strip()==expected
    for line in z.read("SHA256SUMS").decode().splitlines():
        h,n=line.split(maxsplit=1)
        assert sha256(z.read(n.removeprefix("./"))).hexdigest()==h
    return z

def prepare(q):
    n,count,past,digest=spec[q]
    with source(f"enumeration-{q}.zip",digest,old) as z:
        assert int(z.read("enumerate.exit.txt"))==0 and f"final_orbits={count}".encode() in z.read("enumerate.stderr")
        rows=sorted(s.strip() for s in z.read("enumerate.stdout").decode().splitlines() if s.strip())
    assert len(rows)==len(set(rows))==count
    with source("original-review.zip","5258e5da5258850405c7d97932181835e4a294627a9b681eb9513a7ca9766683","f5730d7be12b51a92a85e102441162d4eda72d83") as z:
        data=json.loads(z.read("coverage.json"))
        assert data["groups"]==435 and data["source_head"]==old
        assert dict(q=7,n=22,profiles=32482,complete=True) in data["coverage"]
        assert dict(q=q,n=n,profiles=past,complete=False) in data["coverage"]
    with source("obstructions.zip","614433be79c44e9b7cf52e455fcb69c2ad39c5f2d9cc8c2a10c2935d8951f8ca","44eb3a952e0328e41b659280d357043c4c347010") as z:
        entries=json.loads(z.read("cores.json"))
    usable=[r for r in entries if len(r["profile"].split())<=q]
    (out/"cores.txt").write_text("".join(r["profile"]+"\n" for r in usable))
    (out/"sources.json").write_text(json.dumps(usable)+"\n")
    keep=[];skip=[]
    for i,s in enumerate(rows[past:],past):
        cols=[tuple(map(int,c)) for c in s.split()]
        assert len(cols)==q and tuple(map(sum,zip(*cols)))==(n,)*4
        for rem in combinations(range(q),q-7):
            if all(n-sum(cols[j][v] for j in rem)>=22 for v in range(4)):
                skip.append([i,rem]);break
        else:keep.append(i)
    (out/"all.txt").write_text("\n".join(rows)+"\n")
    (out/"tables.txt").write_text("".join(rows[i]+"\n" for i in keep))
    (out/"subsets.json").write_text(json.dumps(dict(prior=past,removed=skip,kept=keep))+"\n")

def columns(s):return [tuple(map(int,c)) for c in s.split()]

def pack(q):
    s=json.loads((out/"subsets.json").read_bytes())
    rows=(out/"all.txt").read_text().splitlines()
    cuts=list(map(columns,(out/"cores.txt").read_text().splitlines()))
    mapped={}
    for line in (out/"embed.stdout").read_text().splitlines():
        k,j,p,*dest=line.split()
        i=s["kept"][int(k)]
        c=cuts[int(j)];d=columns(rows[i]);p=list(map(int,p));dest=list(map(int,dest))
        assert i not in mapped and len(set(p))==len(p)==len(c[0]) and max(p)<4
        assert len(set(dest))==len(dest)==len(c) and min(dest)>=0 and max(dest)<q
        assert all(a[v]<=d[t][w] for a,t in zip(c,dest) for v,w in enumerate(p))
        mapped[i]=[int(j),p,dest]
    live=[i for i in s["kept"] if i not in mapped]
    excluded={i for i,_ in s["removed"]};old_rows=set(range(s["prior"]))
    assert len(rows)==len(live)+len(mapped)+len(excluded)+len(old_rows)
    assert set(range(len(rows)))==set(live)|set(mapped)|excluded|old_rows
    result=dict(q=q,n=spec[q][0],head=head,total=len(rows),prior=s["prior"],seven=len(excluded),mapped=len(mapped),open=len(live))
    (out/"maps.json").write_text(json.dumps(mapped)+"\n")
    (out/"live.json").write_text(json.dumps(live)+"\n")
    (out/"counts.json").write_text(json.dumps(result)+"\n")
    print(json.dumps(result))

def tools():
    sys.path[:0]=[str(here.parent/d) for d in ("issue16-four-small","issue16-mixed-orders","issue16-four-remaining","issue16-four-remaining/h6-next")]
    from batch import check_words
    from profile_batch import solve
    return solve,check_words

def groups(ids):
    return [ids[i:i+96] for i in range(0,len(ids),96)]

def solve_part(q,part):
    prep=Path("prep")
    assert (prep/"head.txt").read_text().strip()==head
    rows=(prep/"all.txt").read_text().splitlines()
    todo=groups(json.loads((prep/"live.json").read_bytes()))
    solve,words=tools();records=[]
    for j in range(part,len(todo),48):
        ids=todo[j];folder=out/f"group-{j}"
        d=solve([rows[i] for i in ids],Path("solver/bin"),folder,180)
        assert d.pop("profiles")==[rows[i] for i in ids] and int((folder/"solver.exit.txt").read_bytes())==d["exit"]
        if d["status"]=="SAT":
            assert d["exit"]==10 and d["witness_profile"] in [rows[i] for i in ids]
            w=words(d["witness_profile"],d["words"],d["lcs"])
            assert len(w)==4 and all(len(row)==spec[q][0] for row in w)
        elif d["status"]=="UNSAT":
            assert d["exit"]==20 and d["proof_exit"]==int((folder/"verify.exit.txt").read_bytes())==0
            assert "s VERIFIED" in (folder/"verify.stdout").read_text().splitlines() and (folder/"solver.drat.gz").is_file()
        else:assert d["status"]=="UNKNOWN"
        records.append(dict(group=j,ids=ids,decision=d))
    (out/"decisions.json").write_text(json.dumps(records)+"\n")

def collect():
    result={}
    _,check=tools()
    for q in spec:
        prep=Path("covers")/f"short89-cover-{q}-{head}"
        before=json.loads((prep/"counts.json").read_bytes());rows=(prep/"all.txt").read_text().splitlines()
        plan=groups(json.loads((prep/"live.json").read_bytes()));hits={};open_ids=[];words=[];counts=Counter()
        for p in range(48):
            report=Path("briefs")/f"short89-brief-{q}-{p}-{head}"
            assert (report/"head.txt").read_text().strip()==head and int((report/"solve.exit.txt").read_bytes())==0
            for r in json.loads((report/"decisions.json").read_bytes()):
                j=r["group"];ids=r["ids"];d=r["decision"]
                assert j not in hits and j%48==p and ids==plan[j]
                hits[j]=r;counts[d["status"]]+=len(ids)
                if d["status"]=="SAT":
                    w=check(d["witness_profile"],d["words"],d["lcs"])
                    assert d["witness_profile"] in [rows[i] for i in ids] and all(len(v)==spec[q][0] for v in w)
                    words.append(dict(words=w,lcs=d["lcs"],profile=d["witness_profile"]))
                if d["status"]!="UNSAT":open_ids.extend(ids)
        assert set(hits)==set(range(len(plan))) and sum(counts.values())==before["open"]
        result[q]=dict(before=before,groups=len(plan),status_by_spectra=counts,unexcluded=open_ids,witnesses=words)
    (out/"coverage.json").write_text(json.dumps(result)+"\n")
    print(json.dumps({q:dict(groups=r["groups"],unexcluded=len(r["unexcluded"]),witnesses=len(r["witnesses"])) for q,r in result.items()}))

if __name__=="__main__":
    mode=sys.argv[1]
    if mode=="collect":collect()
    elif mode=="solve":solve_part(*map(int,sys.argv[2:]))
    elif mode=="prepare":prepare(int(sys.argv[2]))
    else:
        assert mode=="pack"
        pack(int(sys.argv[2]))
