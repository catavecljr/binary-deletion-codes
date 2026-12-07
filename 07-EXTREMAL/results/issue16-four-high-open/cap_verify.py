"""Replay the two restricted optima from physical witnesses and PR 28 frequency tables."""
from bisect import bisect_left
from collections import Counter
import gzip
from hashlib import file_digest,sha256
from itertools import combinations
import json
from pathlib import Path
import shutil
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

here=Path(__file__).resolve().parent
root=here.parent
sys.path[:0]=[str(root/x) for x in ("issue16-four-coupled","issue16-four-small","issue16-four-remaining","issue16-three")]
from sources import collect
from four_orders import write, split_columns
from experiment import execute

def lcs_dp(a,b):
    prev=[0]*(len(b)+1)
    for x in a:
        curr=[0]
        for j,y in enumerate(b):
            curr.append(prev[j]+1 if x==y else max(curr[-1],prev[j+1]))
        prev=curr
    return prev[-1]

def lcs_positions(a,b):
    ends=[]
    for x in a:
        for j in reversed(range(len(b))):
            if b[j]!=x:continue
            k=bisect_left(ends,j)
            if k==len(ends):ends.append(j)
            else:ends[k]=j
    return len(ends)

def witnesses(out):
    results=[]
    for q,n,high,p in ((12,34,0,root/"issue16-four-certificates/support3-even.jsonl"),
                       (14,38,0,root/"issue16-four-certificates/support3-even.jsonl"),
                       (14,39,2,root/"issue16-four-remaining/cross-witnesses.jsonl")):
        raw=p.read_bytes()
        r,=[r for r in map(json.loads,raw.splitlines()) if (r["q"],r["n"])==(q,n) and "words" in r]
        words=r["words"]
        alphabets=list(map(set,words))
        common=sorted(set.intersection(*alphabets))
        assert len(words)==4 and len(common)==high and len(set.union(*alphabets))==q
        assert all(len(v)==n and max(Counter(v).values())<=4 for v in words)
        dp=[lcs_dp(a,b) for a,b in combinations(words,2)]
        assert dp==[lcs_positions(a,b) for a,b in combinations(words,2)] and max(dp)<=4
        assert dp==r.get("pair_lcs",r.get("lcs"))
        results.append(dict(q=q,n=n,source=p.name,source_sha256=sha256(raw).hexdigest(),words=words,
                            frequencies=[dict(sorted(Counter(v).items())) for v in words],common=common,lcs=dp))
    (out/"witnesses.json").write_text(json.dumps(results)+"\n")
    print(json.dumps([(r["q"],r["n"],r["common"],r["lcs"]) for r in results]))

def members(z):
    for line in z.read("SHA256SUMS").decode().splitlines():
        h,n=line.split(maxsplit=1)
        with z.open(n.removeprefix("./")) as f:assert file_digest(f,"sha256").hexdigest()==h

def proof(part,out):
    source="c5ac1c77cfc7f4dcc2038a85fd5cbdd1a5f028a5"
    archive=Path("archives")
    archive.mkdir(exist_ok=True)
    receipt=json.loads((here/"physical.json").read_bytes())
    assert receipt["head"]==source and receipt["run"]==47792018071
    src=here/"accepted-summary.zip"
    assert sha256(src.read_bytes()).hexdigest()=="2a33fa482df1b178a5152c16f91ac490aff769b98e33af74d1a5e4f1eb73ebe3"
    with ZipFile(src) as z:
        assert z.read("head.txt").decode().strip()=="aab6d5f9568ebe0460af1de65101e28b93f01e15" and int(z.read("combine.exit.txt"))==0
        manifest={n:h for h,n in (line.split(maxsplit=1) for line in z.read("full-package.SHA256SUMS").decode().splitlines())}
    tables=[]
    for q,n,size in ((12,35,63),(14,40,51)):
        name=f"single-open-{q}.txt";raw=(here/name).read_bytes()
        assert sha256(raw).hexdigest()==manifest["./source/"+name]
        lines=raw.decode().splitlines();assert len(lines)==len(set(lines))==size
        tables.extend((q,n,i,p) for i,p in enumerate(lines))
    name=f"four-open-proof-{part}-{source}"
    vals=[r for r in receipt["cases"] if r["index"]%38==part]
    assert len(vals)==3 and len({(r["artifact"],r["zip_sha256"]) for r in vals})==1
    collect(name,dict(id=vals[0]["artifact"],sha256=vals[0]["zip_sha256"]),archive,source,receipt["run"])
    checked=[]
    with ZipFile(archive/(name+".zip")) as z:
        members(z)
        assert int(z.read("solve.exit.txt"))==0
        decisions=json.loads(z.read("decisions.json"))
        for r,record in zip(vals,decisions,strict=True):
            i=r["index"];q,n,num,p=tables[i];pre=f"case-{i}/"
            d=record["decision"]
            assert (r["q"],r["table"],record["q"],record["n"],record["number"],record["profile"])==(q,num,q,n,num,p)
            assert d==json.loads(z.read(pre+"decision.json")) and d["profile"]==p and d["status"]=="UNSAT"
            assert d["exit"]==int(z.read(pre+"solver.exit.txt"))==20 and d["proof_exit"]==int(z.read(pre+"verify.exit.txt"))==0
            assert "s VERIFIED" in z.read(pre+"verify.stdout").decode().splitlines()
            cols=split_columns(p)
            assert len(cols)==q and tuple(map(sum,zip(*cols)))==(n,)*4 and sum(all(c) for c in cols)==4
            with TemporaryDirectory() as tmp:
                tmp=Path(tmp);cnf=tmp/"regenerated.cnf";physical=tmp/"original.cnf";drat=tmp/"original.drat"
                write(tuple(c for c in cols if sum(x>0 for x in c)>=3),cnf)
                for key,path in (("instance.cnf",physical),("solver.drat",drat)):
                    with z.open(pre+key+".gz") as packed,gzip.GzipFile(fileobj=packed) as f,path.open("wb") as dest:shutil.copyfileobj(f,dest)
                for key,path,value in (("instance",cnf,r["cnf"]),("instance",physical,r["cnf"]),("proof",drat,r["drat"])):
                    with path.open("rb") as f:assert file_digest(f,"sha256").hexdigest()==value==d[key]["sha256"]
                    assert path.stat().st_size==d[key]["size"]
                assert execute(out/f"case-{i}",[str(Path("solver/bin/drat-trim").resolve()),str(cnf),str(drat),"-t","600"],620)==0
                assert "s VERIFIED" in (out/f"case-{i}.stdout").read_text().splitlines()
            checked.append(r)
    (out/"checked.json").write_text(json.dumps(checked)+"\n")

if __name__=="__main__":
    if sys.argv[1]=="witnesses":witnesses(Path("evidence"))
    else:
        assert sys.argv[1]=="proof"
        proof(int(sys.argv[2]),Path("evidence"))
