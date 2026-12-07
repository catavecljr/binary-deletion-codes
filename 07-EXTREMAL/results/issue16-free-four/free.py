"""Complete position-based LCS decision, split only by the anchor row's multiplicity partition."""
from collections import Counter
from hashlib import file_digest
from itertools import combinations, combinations_with_replacement, product
from pathlib import Path
import gzip
import json
import shutil
import sys
from tempfile import TemporaryFile

here=Path(__file__).resolve().parent
res=here.parent
sys.path[:0]=[str(res/x) for x in ("issue16-word-quotients","issue16-four-high-open","issue16-critical81","issue16-three")]
from odd_joint_cnf import Formula,neg
from quotients import levels
from cap_verify import lcs_dp,lcs_positions
from experiment import execute

def shapes(q,n):
    return [tuple(reversed(x)) for x in combinations_with_replacement(range(5),q) if sum(x)==n]

def make(q,n,k,shape,subsets,path):
    assert len(shape)==q and sum(shape)==n and tuple(sorted(shape,reverse=True))==tuple(shape)
    with TemporaryFile("w+b") as s:
        f=Formula(s)
        rows=[[[f.var() for a in range(q)] for j in range(n)] for i in range(4)]
        counts=[]
        for i,row in enumerate(rows):
            for pos in row:f.one(pos)
            count=[levels(f,[pos[a] for pos in row],4) for a in range(q)]
            counts.append(count)
            for a,t in enumerate(count):
                f.clause(neg(t[5]))
                if i==0:
                    f.clause(t[shape[a]]);f.clause(neg(t[shape[a]+1]))
            if i:
                f.clause(neg(levels(f,[t[4] for t in count],shape.count(4))[shape.count(4)+1]))
        for a in range(q-1):
            if shape[a]!=shape[a+1] or not shape[a]:continue
            seen=False
            for pos in rows[0]:
                f.clause(-pos[a+1],seen)
                seen=f.disj((seen,pos[a]))
        if subsets:
            bounds={5:15,6:18,7:21,8:24}
            for a in range(q):
                f.clause(*(r[a][n-bounds[q-1]] for r in counts))
            t=n-bounds[q-2]
            for a,b in combinations(range(q),2):
                options=[]
                for r in counts:
                    for j in range(max(0,t-4),min(4,t)+1):options.append(f.conj((r[a][j],r[b][t-j])))
                f.clause(*options)
        zero=[True]+[False]*(k+1)
        for u,v in combinations(range(4),2):
            previous=[zero for j in range(n+1)]
            for i,pu in enumerate(rows[u]):
                curr=[zero]
                for j,pv in enumerate(rows[v]):
                    match=f.var()
                    for a in range(q):f.clause(-pu[a],-pv[a],match)
                    cell=[True]+[f.var() if h<=min(i+1,j+1) else False for h in range(1,k+2)]
                    for h in range(1,min(i+1,j+1,k+1)+1):
                        f.clause(neg(previous[j+1][h]),cell[h])
                        f.clause(neg(curr[-1][h]),cell[h])
                        f.clause(-match,neg(previous[j][h-1]),cell[h])
                    curr.append(cell)
                previous=curr
            f.clause(neg(previous[-1][k+1]))
        with path.open("wb") as stream:
            stream.write(f"p cnf {f.variables} {f.clauses}\n".encode());s.seek(0);shutil.copyfileobj(s,stream)
    with path.open("rb") as stream:d=file_digest(stream,"sha256").hexdigest()
    return rows,d

def control():
    stats=Counter();out=Path("evidence");num=0
    for q,n,k in ((2,3,1),(2,3,2),(2,4,2),(2,4,3),(3,3,1),(3,3,2)):
        words=list(product(range(q),repeat=n))
        surviving=set()
        matches={(a,b):lcs_dp(a,b)<=k for a,b in combinations(words,2)}
        for ids in combinations(range(len(words)),4):
            code=[words[i] for i in ids]
            if not all(matches[a,b] for a,b in combinations(code,2)):continue
            types=[tuple(sorted((w.count(a) for a in range(q)),reverse=True)) for w in code]
            most=max(v.count(4) for v in types)
            surviving.update(v for v in types if v.count(4)==most)
        for shape in shapes(q,n):
            path=Path("tiny.cnf");make(q,n,k,shape,False,path)
            rc=execute(out/f"tiny-{num}",[str(Path("solver/bin/cadical").resolve()),str(path)],40)
            assert rc==(10 if shape in surviving else 20)
            stats[str(rc)]+=1;num+=1
    assert set(stats)=={"10","20"}
    print(json.dumps(stats))

def plan():
    tasks=[dict(q=q,n=n,shape=s) for q,n in ((7,21),(8,24),(9,27)) for s in shapes(q,n)]
    Path("evidence/plan.json").write_text(json.dumps(tasks)+"\n")
    print(json.dumps(list(range(len(tasks)))))

def run(i):
    r=json.loads(Path("inputs/plan.json").read_bytes())[i];q,n=r["q"],r["n"]
    out=Path("evidence");cnf=Path("words.cnf");proof=Path("proof.drat");bin=Path("solver/bin").resolve()
    rows,h=make(q,n,4,r["shape"],True,cnf)
    rc=execute(out/"solver",[str(bin/"cadical"),"-t","600",str(cnf),str(proof)],625)
    ans=dict(r,index=i,solver_exit=rc,status="UNKNOWN",physical_cnf=h)
    if rc==10:
        model={int(x) for l in (out/"solver.stdout").read_text().splitlines() if l.startswith("v ") for x in l[2:].split() if int(x)>0}
        w=[]
        for row in rows:
            s=[]
            for pos in row:
                a,=[j for j,v in enumerate(pos) if v in model];s.append(a)
            w.append(s)
        assert all(len(s)==n and max(Counter(s).values())<=4 for s in w)
        labels=[lcs_dp(a,b) for a,b in combinations(w,2)]
        assert max(labels)<=4 and labels==[lcs_positions(a,b) for a,b in combinations(w,2)]
        assert [w[0].count(a) for a in range(q)]==r["shape"]
        ans.update(status="SAT",words=w,lcs=labels)
    elif rc==20:
        vc=execute(out/"verify",[str(bin/"drat-trim"),str(cnf),str(proof),"-t","1200"],1230);ans["verify_exit"]=vc
        if vc==0 and "s VERIFIED" in (out/"verify.stdout").read_text().splitlines():ans["status"]="UNSAT"
    else:assert rc in (0,124)
    for p in ([cnf,proof] if rc==20 else [cnf]):
        with p.open("rb") as f,gzip.open(out/(p.name+".gz"),"wb",compresslevel=1) as g:shutil.copyfileobj(f,g)
        with p.open("rb") as f:ans[p.name]=file_digest(f,"sha256").hexdigest()
    (out/"result.json").write_text(json.dumps(ans)+"\n")
    print(json.dumps(ans))

def summary():
    tasks=json.loads(Path("inputs/plan.json").read_bytes());data={}
    for j,r in enumerate(tasks):
        path,=Path("briefs").glob(f"free-brief-{j}-*/result.json")
        row=json.loads(path.read_bytes());q=r["q"]
        assert (row["index"],row["q"],row["n"],row["shape"])==(j,q,r["n"],r["shape"])
        if row["status"]=="UNSAT":assert row["solver_exit"]==20 and row["verify_exit"]==0
        elif row["status"]=="SAT":
            w=row["words"];assert len(w)==4 and all(len(v)==r["n"] and max(Counter(v).values())<=4 for v in w)
            assert [lcs_positions(a,b) for a,b in combinations(w,2)]==row["lcs"] and max(row["lcs"])<=4
        else:assert row["status"]=="UNKNOWN"
        data.setdefault(q,[]).append(row)
    for q,rows in data.items():assert {tuple(r["shape"]) for r in rows}==set(shapes(q,rows[0]["n"]))
    Path("evidence/results.json").write_text(json.dumps(data)+"\n")
    print(json.dumps({q:Counter(r["status"] for r in rs) for q,rs in data.items()}))

if __name__=="__main__":
    if sys.argv[1]=="plan":plan()
    elif sys.argv[1]=="selftest":control()
    elif sys.argv[1]=="summary":summary()
    else:
        assert sys.argv[1]=="solve"
        run(int(sys.argv[2]))
