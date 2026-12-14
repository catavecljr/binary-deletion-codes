"""Exact common orders on the full PR32 Hall census. Keep the two exceptional rows separate."""
from collections import Counter
from hashlib import sha256
from itertools import combinations
from pathlib import Path
from zipfile import ZipFile
import json,os,sys

here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/"issue16-four-small"))
from profile_batch import solve
out=Path("evidence")
head=os.environ["GITHUB_SHA"]
prior="a0d4d06a266c1ec7112ccbd5b95b061fff994933"
def prepare():
    p=Path("source.zip")
    assert sha256(p.read_bytes()).hexdigest()=="76c1d36eb3c286d2431d7d8c3cca0280dc1a59481831dc9ca87b873558ee21d9"
    with ZipFile(p) as z:
        assert z.read("head.txt").decode().strip()==prior and int(z.read("collect.exit.txt"))==0
        for line in z.read("SHA256SUMS").decode().splitlines():
            h,f=line.split(maxsplit=1)
            assert sha256(z.read(f.removeprefix("./"))).hexdigest()==h
        raw=z.read("tables.txt")
        assert sha256(raw).hexdigest()==json.loads(z.read("summary.json"))["sha256"]=="43e5be35830eb84ce4d56994adde1e790b651c096b55f817acc4ea92bdac1529"
    tables=raw.decode().splitlines()
    assert len(set(tables))==len(tables)==19480
    single=[];double=[]
    for i,t in enumerate(tables):
        cols=[tuple(map(int,c)) for c in t.split()]
        assert len(cols)==14 and all(len(c)==4 and 0<sum(c) and max(c)<=4 for c in cols)
        high=[c for c in cols if all(c)]
        assert len(high)==5 and tuple(map(sum,zip(*cols)))==(40,)*4
        adj=[{j for j,x in enumerate(row) if x==1} for row in zip(*high)]
        if min(map(len,adj))==0:single.append(i)
        else:
            assert any(len(a|b)==1 for a,b in combinations(adj,2))
            double.append(i)
    assert double==[16992,16993]
    groups=[[i] for i in double]+[single[k:k+64] for k in range(0,len(single),64)]
    assert len(groups)==307 and sorted(i for g in groups for i in g)==list(range(19480))
    (out/"tables.txt").write_bytes(raw)
    (out/"groups.json").write_text(json.dumps(groups)+"\n")
    print(len(groups),len(single),len(double))

def lcs(a,b):
    v=[0]*(len(b)+1)
    for x in a:
        prev=v;v=[0]
        for j,y in enumerate(b):
            v.append(prev[j]+1 if x==y else max(v[-1],prev[j+1]))
    return v[-1]

def verify(dec,block):
    assert dec["instance"]["archived"]
    if dec["status"]=="UNSAT":
        assert (dec["exit"],dec["proof_exit"])==(20,0) and dec["proof"]["archived"]
    elif dec["status"]=="SAT":
        assert dec["exit"]==10 and dec["witness_profile"] in block
        cols=[tuple(map(int,c)) for c in dec["witness_profile"].split()]
        words=dec["words"]
        assert len(words)==4 and all(len(w)==40 for w in words)
        for i,w in enumerate(words):
            assert Counter(w)==+Counter({j:c[i] for j,c in enumerate(cols)})
        pairs=[lcs(a,b) for a,b in combinations(words,2)]
        assert pairs==dec["lcs"] and max(pairs)<=4
    else:assert dec["status"]=="UNKNOWN"

def run(part,seq,groups):
    records=[]
    for j in range(part,len(groups),80):
        ids=groups[j];block=[seq[t] for t in ids];folder=out/f"case-{j}"
        d=solve(block,Path("solver/bin"),folder,900 if j<2 else 480)
        assert d.pop("profiles")==block and d["exit"]==int((folder/"solver.exit.txt").read_bytes())
        verify(d,block)
        if d["status"]=="UNSAT":
            assert int((folder/"verify.exit.txt").read_bytes())==0
            assert "s VERIFIED" in (folder/"verify.stdout").read_text().splitlines()
        records.append(dict(group=j,ids=ids,decision=d))
        print(j,d["status"],d["exit"],d.get("proof_exit"),flush=True)
    (out/"decisions.json").write_text(json.dumps(records)+"\n")

def collect(seq,groups):
    records={};counts={1:Counter(),2:Counter()};pending=[];examples=[]
    for p in range(80):
        d=Path("parts")/f"hallord-brief-{p}-{head}"
        assert (d/"head.txt").read_text().strip()==head and int((d/"solve.exit.txt").read_bytes())==0
        for row in json.loads((d/"decisions.json").read_bytes()):
            j=row["group"];ids=row["ids"];dec=row["decision"]
            assert j not in records and j%80==p and ids==groups[j]
            verify(dec,[seq[i] for i in ids])
            records[j]=row
            if dec["status"]=="UNSAT":counts[2 if j<2 else 1]["excluded"]+=len(ids)
            else:
                counts[2 if j<2 else 1]["not_excluded"]+=len(ids)
                pending.append(j)
                if dec["status"]=="SAT":examples.append(dec)
    assert sorted(records)==list(range(307)) and sorted(i for g in groups for i in g)==list(range(19480))
    res=dict(head=head,source=prior,counts=counts,pending=sorted(pending),witnesses=examples,records=[records[j] for j in sorted(records)])
    (out/"coverage.json").write_text(json.dumps(res)+"\n")
    print(counts,len(pending),len(examples))

if __name__=="__main__":
    mode=sys.argv[1]
    if mode=="prepare":prepare()
    else:
        rows=Path("prep/tables.txt").read_text().splitlines()
        groups=json.loads(Path("prep/groups.json").read_bytes())
        if mode=="solve":run(int(sys.argv[2]),rows,groups)
        else:
            assert mode=="collect"
            collect(rows,groups)
