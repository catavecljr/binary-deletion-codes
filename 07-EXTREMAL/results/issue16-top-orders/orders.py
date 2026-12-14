"""Test the survivors of the 12-common orientation census."""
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
prior="a4e9b89c05489c6a76b62bfae67bbed032471cc9"
def prepare():
    import concurrent.futures,io,re,subprocess
    index=json.loads((here/"inputs.json").read_bytes())
    def read(x):
        h,i,aid,digest=x
        N,n={12:(2010,40),13:(84,8)}[h]
        cmd=["gh","api",f"repos/catavecljr/binary-deletion-codes/actions/artifacts/{aid}/zip"]
        for _ in range(4):
            r=subprocess.run(cmd,capture_output=True)
            print(cmd,r.returncode,sha256(r.stdout).hexdigest(),flush=True)
            if r.returncode==0 and sha256(r.stdout).hexdigest()==digest:break
        else:raise RuntimeError(aid)
        with ZipFile(io.BytesIO(r.stdout)) as z:
            for line in z.read("SHA256SUMS").decode().splitlines():
                dg,f=line.split(maxsplit=1)
                assert sha256(z.read(f.removeprefix("./"))).hexdigest()==dg
            assert z.read("head.txt").decode().strip()==prior
            assert all(int(z.read(k+".exit.txt"))==0 for k in ["search","source","compile"])
            text=z.read("search.stderr").decode()
            ids=[int(line.split()[1]) for line in text.splitlines() if line.startswith("completed ")]
            assert ids==list(range(i,N,n))
            src=here.parent/"issue16-tight-orient"/f"types-{h}.txt"
            assert sha256(src.read_bytes()).hexdigest() in z.read("source.stdout").decode()
            types=src.read_text().splitlines()
            assert len(types)==N and len(set(types))==N
            hist={tuple(sorted(types[j].split())) for j in ids}
            rows=[line.strip() for line in z.read("search.stdout").decode().splitlines()]
            assert text.strip().endswith("final_orbits="+str(len(rows)))
            for t in rows:
                c=t.split()
                assert tuple(sorted("".join(sorted(col)) for col in c)) in hist
                assert len(c)==14 and sum("0" not in col for col in c)==h
                assert tuple(sum(map(int,row)) for row in zip(*c))==(40,)*4
            if h==13:assert not rows
            return rows
    assert [(h,i) for h,i,_,_ in index]==[(h,i) for h,n in [(12,40),(13,8)] for i in range(n)]
    with concurrent.futures.ThreadPoolExecutor(4) as pool:
        tables=sorted(t for block in pool.map(read,index) for t in block)
    assert len(tables)==len(set(tables))==22494
    groups=[list(range(i,min(i+64,len(tables)))) for i in range(0,len(tables),64)]
    (out/"tables.txt").write_text(chr(10).join(tables)+chr(10))
    (out/"groups.json").write_text(json.dumps(groups)+chr(10))
    (out/"inputs.json").write_text(json.dumps(index)+chr(10))
    print(len(tables),len(groups))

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
        d=solve(block,Path("solver/bin"),folder,480)
        assert d.pop("profiles")==block and d["exit"]==int((folder/"solver.exit.txt").read_bytes())
        verify(d,block)
        if d["status"]=="UNSAT":
            assert int((folder/"verify.exit.txt").read_bytes())==0
            assert "s VERIFIED" in (folder/"verify.stdout").read_text().splitlines()
        records.append(dict(group=j,ids=ids,decision=d))
        print(j,d["status"],d["exit"],d.get("proof_exit"),flush=True)
    (out/"decisions.json").write_text(json.dumps(records)+"\n")

def collect(seq,groups):
    records={};counts={12:Counter()};pending=[];examples=[]
    for p in range(80):
        d=Path("parts")/f"topord-brief-{p}-{head}"
        assert (d/"head.txt").read_text().strip()==head and int((d/"solve.exit.txt").read_bytes())==0
        for row in json.loads((d/"decisions.json").read_bytes()):
            j=row["group"];ids=row["ids"];dec=row["decision"]
            assert j not in records and j%80==p and ids==groups[j]
            verify(dec,[seq[i] for i in ids])
            records[j]=row
            if dec["status"]=="UNSAT":counts[12]["excluded"]+=len(ids)
            else:
                counts[12]["not_excluded"]+=len(ids)
                pending.append(j)
                if dec["status"]=="SAT":examples.append(dec)
    assert sorted(records)==list(range(len(groups))) and sorted(i for g in groups for i in g)==list(range(len(seq)))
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
