"""Test the survivors of the 11-common orientation census."""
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
prior="fef565be1ece2f297c0ae2c4d466a8a1e76c28f4"
aid=17117464813
digest="b914e170c07e1a1375789776c269f987b348f28b425ce078eedb7df599993c7f"
live_digest="48080e3970b152ccd4b0b109298e89c64974cc744c4d94def28b923a19ab1ebf"
table_digest="6f6a29b95f09cc4f36f84421c5ac8998d2fc469c0e3132d1e0b8aa0f1e7c9e0e"
parts=128

def read_live(directory):
    data=(directory/"remaining.txt").read_bytes()
    assert sha256(data).hexdigest()==live_digest
    live=list(map(int,data.splitlines()))
    assert len(live)==507782 and live==sorted(set(live))
    return live

def prepare():
    import subprocess,io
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
        assert all(int(z.read(k+".exit.txt"))==0 for k in ["prepare","compile","screen","verify"])
        s=json.loads(z.read("summary.json"))
        assert s["head"]==prior and (s["total"],s["cut"],s["remaining"])==(526108,18326,507782)
        for name,dg in s["sha256"].items():assert sha256(z.read(name)).hexdigest()==dg
        for name in ["tables.txt","remaining.txt","summary.json"]:(out/name).write_bytes(z.read(name))
        removed=[int(row.split()[0]) for row in z.read("cut.tsv").splitlines()]
    live=read_live(out)
    assert sorted(removed+live)==list(range(526108))
    data=(out/"tables.txt").read_bytes()
    assert sha256(data).hexdigest()==table_digest
    tables=data.decode().splitlines()
    assert len(tables)==526108
    # Similar profiles share more fixed counts. Keep the original IDs in every group.
    ordered=sorted(live,key=tables.__getitem__)
    groups=[ordered[i:i+512] for i in range(0,len(ordered),512)]
    assert len(groups)==992 and sorted(i for g in groups for i in g)==live
    (out/"groups.json").write_text(json.dumps(groups)+"\n")
    print(len(removed),len(live),len(groups),parts)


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
    for j in range(part,len(groups),parts):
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
    records={};counts={11:Counter()};pending=[];examples=[]
    for p in range(parts):
        d=Path("parts")/f"h11ord-brief-{p}-{head}"
        assert (d/"head.txt").read_text().strip()==head and int((d/"solve.exit.txt").read_bytes())==0
        for row in json.loads((d/"decisions.json").read_bytes()):
            j=row["group"];ids=row["ids"];dec=row["decision"]
            assert j not in records and j%parts==p and ids==groups[j]
            verify(dec,[seq[i] for i in ids])
            records[j]=row
            if dec["status"]=="UNSAT":counts[11]["excluded"]+=len(ids)
            else:
                counts[11]["not_excluded"]+=len(ids)
                pending.append(j)
                if dec["status"]=="SAT":examples.append(dec)
    assert sorted(records)==list(range(len(groups))) and sorted(i for g in groups for i in g)==read_live(Path("prep"))
    res=dict(head=head,source=prior,cut_artifact=aid,remaining_sha256=live_digest,counts=counts,pending=sorted(pending),witnesses=examples,records=[records[j] for j in sorted(records)])
    (out/"coverage.json").write_text(json.dumps(res)+"\n")
    print(counts,len(pending),len(examples))

if __name__=="__main__":
    mode=sys.argv[1]
    if mode=="prepare":prepare()
    else:
        rows=Path("prep/tables.txt").read_text().splitlines()
        groups=json.loads(Path("prep/groups.json").read_bytes())
        live=read_live(Path("prep"))
        assert sha256(Path("prep/tables.txt").read_bytes()).hexdigest()==table_digest
        assert len(rows)==526108 and len(groups)==992 and all(0<len(g)<=512 for g in groups)
        assert sorted(i for g in groups for i in g)==live
        if mode=="solve":run(int(sys.argv[2]),rows,groups)
        else:
            assert mode=="collect"
            collect(rows,groups)
