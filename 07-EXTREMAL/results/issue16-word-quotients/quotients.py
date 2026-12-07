"""Decide ordered subsequences under every surjection to a specified smaller alphabet."""
from collections import Counter,defaultdict
import gzip
from hashlib import file_digest
from itertools import combinations
import json
from pathlib import Path
import shutil
import sys
from tempfile import TemporaryFile

here=Path(__file__).resolve().parent
res=here.parent
sys.path[:0]=[str(res/p) for p in ("issue16-critical81","issue16-four-small","issue16-four-high-open")]
from odd_joint_cnf import Formula,neg
from small_witnesses import witness
from cap_verify import lcs_dp,lcs_positions

def checked(words):
    assert len(words)==4 and all(max(Counter(w).values())<=4 for w in words)
    a=[lcs_dp(u,v) for u,v in combinations(words,2)]
    assert a==[lcs_positions(u,v) for u,v in combinations(words,2)] and max(a)<=4
    return a

def cases():
    seq=defaultdict(list)
    def add(q,w):
        w=list(map(list,w))
        if w in seq[q]:return
        assert set.union(*map(set,w))==set(range(q))
        checked(w)
        seq[q].append(w)
    for q in range(7,29):add(q,witness(q))
    for n in ("even","more","constructions"):
        for r in map(json.loads,(res/f"issue16-four-certificates/support3-{n}.jsonl").read_bytes().splitlines()):
            if r.get("words") and r["q"]>=7:add(r["q"],r["words"])
    for r in map(json.loads,(res/"issue16-four-remaining/cross-witnesses.jsonl").read_bytes().splitlines()):
        add(r["q"],r["words"])
    result=[]
    for q in [*range(7,20),21,22,23,25]:
        n=1+max(min(map(len,w)) for w in seq[q])
        width=3 if q in (7,8,9,21,25) else 2
        for Q in range(q+1,min(28,q+width)+1):
            for i,w in enumerate(seq[Q]):
                if min(map(len,w))>=n:result.append(dict(q=q,n=n,source_q=Q,source=i,words=w))
    return result

def levels(f,lits,n):
    threshold=[True]+[False]*(n+1)
    for b in lits:
        threshold=[True]+[f.disj((x,f.conj((b,y)))) for x,y in zip(threshold[1:],threshold)]
    return threshold

def exactly(f,lits,n):
    t=levels(f,lits,n);f.clause(t[n]);f.clause(neg(t[n+1]))

def encode_words(f,words,q,n,limit):
    letters=sorted(set.union(*map(set,words)))
    pairs={pair:f.var() for pair in combinations(letters,2)}
    def equal(a,b):return True if a==b else pairs[tuple(sorted((a,b)))]
    for a,b,c in combinations(letters,3):
        x,y,z=equal(a,b),equal(a,c),equal(b,c)
        f.clause(-x,-y,z);f.clause(-x,-z,y);f.clause(-y,-z,x)
    nonminimal={a:f.disj(equal(a,b) for b in letters if b<a) for a in letters}
    exactly(f,nonminimal.values(),len(letters)-q)
    keep=[[f.var() for _ in w] for w in words]
    present={}
    for a in letters:
        present[a]=f.disj(k for w,live in zip(words,keep) for x,k in zip(w,live) if x==a)
    for a in letters:
        f.clause(nonminimal[a],*(f.conj((equal(a,b),present[b])) for b in letters if b>=a))
    for w,live in zip(words,keep):
        exactly(f,[-x for x in live],len(w)-n)
        for a in letters:
            positions=[f.conj((k,equal(a,x))) for x,k in zip(w,live) if x>=a]
            f.clause(nonminimal[a],neg(levels(f,positions,4)[5]))
    for u,v in combinations(range(len(words)),2):
        other=words[v];zero=[True]+[False]*(limit+1)
        previous=[zero for _ in range(len(other)+1)]
        for i,x in enumerate(words[u]):
            cur=[zero]
            for j,y in enumerate(other):
                eq=equal(x,y)
                cell=[True]+[f.var() if h<=min(i+1,j+1) else False for h in range(1,limit+2)]
                for h in range(1,limit+2):
                    if cell[h] is False:continue
                    f.clause(neg(cur[-1][h]),cell[h])
                    f.clause(neg(previous[j+1][h]),cell[h])
                    f.clause(-keep[u][i],-keep[v][j],neg(eq),neg(previous[j][h-1]),cell[h])
                cur.append(cell)
            previous=cur
        f.clause(neg(previous[-1][limit+1]))
    return keep,pairs

def build(row,cnf,limit=4):
    with TemporaryFile("w+b") as temp:
        f=Formula(temp)
        keep,pairs=encode_words(f,row["words"],row["q"],row["n"],limit)
        with cnf.open("wb") as out:
            out.write(f"p cnf {f.variables} {f.clauses}\n".encode())
            temp.seek(0);shutil.copyfileobj(temp,out)
    with cnf.open("rb") as s:d=file_digest(s,"sha256").hexdigest()
    return keep,pairs,d

def run(i):
    from experiment import execute
    out=Path("evidence");row=json.loads(Path("inputs/plan.json").read_bytes())[i]
    words=row["words"];checked(words)
    cnf=Path("instance.cnf");proof=Path("proof.drat")
    keep,pairs,digest=build(row,cnf)
    solver=Path("solver/bin").resolve()
    rc=execute(out/"solver",[str(solver/"cadical"),"-t","300",str(cnf),str(proof)],320)
    ans=dict(index=i,q=row["q"],n=row["n"],cnf=digest,solver_exit=rc,status="UNKNOWN")
    if rc==10:
        model={int(x) for l in (out/"solver.stdout").read_text().splitlines() if l.startswith("v ") for x in l[2:].split() if int(x)>0}
        labels=sorted(set.union(*map(set,words)))
        classes={x:min([x]+[y for y in labels if y<x and pairs[y,x] in model]) for x in labels}
        assert len(set(classes.values()))==row["q"]
        assert all((classes[a]==classes[b])==(v in model) for (a,b),v in pairs.items())
        refs=[[j for j,var in enumerate(ids) if var in model] for ids in keep]
        output=[[classes[w[j]] for j in ref] for w,ref in zip(words,refs)]
        assert len(set.union(*map(set,output)))==row["q"] and all(len(w)==row["n"] for w in output)
        renumber={v:k for k,v in enumerate(sorted(set(classes.values())))}
        output=[[renumber[x] for x in w] for w in output]
        ans.update(status="SAT",classes=[renumber[classes[x]] for x in labels],positions=refs,words=output,lcs=checked(output))
    elif rc==20:
        v=execute(out/"verify",[str(solver/"drat-trim"),str(cnf),str(proof),"-t","420"],440)
        ans["verify_exit"]=v
        if v==0 and "s VERIFIED" in (out/"verify.stdout").read_text().splitlines():ans["status"]="UNSAT"
    else:assert rc in (0,124)
    for path in ([cnf,proof] if rc==20 else [cnf]):
        with path.open("rb") as f,gzip.open(out/(path.name+".gz"),"wb",compresslevel=1) as g:shutil.copyfileobj(f,g)
        with path.open("rb") as f:ans[path.name]=file_digest(f,"sha256").hexdigest()
    (out/"result.json").write_text(json.dumps(ans)+"\n")
    print(json.dumps({k:v for k,v in ans.items() if k not in ("words","positions")}))

def selftest():
    from itertools import product
    from experiment import execute
    seeds=[[[0,1,2],[2,1,0],[1,2,0],[1,0,2]],
           [[0,1,0,2],[3,0,2,0],[1,3,1,2],[2,0,3,2]],
           [[0,0,0,1,1],[2,2,2,0,0],[1,2,0,0,1],[0,1,2,1,2]]]
    out=Path("evidence");hist=Counter()
    tests=list(product(seeds,[(1,2,1),(2,2,1),(2,2,2),(2,3,2),(2,3,3),(3,3,2)]))
    tests.extend([(seeds[-1],(1,5,5)),(seeds[-1],(2,5,5))])
    for j,(words,(q,n,limit)) in enumerate(tests):
        Q=1+max(max(w) for w in words)
        brute=False
        for m in product(range(q),repeat=Q):
            if len(set(m))!=q or m[0]!=0:continue
            options=[]
            for w in words:
                opts={tuple(m[w[i]] for i in ix) for ix in combinations(range(len(w)),n)}
                options.append([v for v in opts if max(Counter(v).values())<=4])
            for rows in product(*options):
                if len(set.union(*map(set,rows)))==q and all(lcs_positions(a,b)<=limit for a,b in combinations(rows,2)):
                    brute=True;break
            if brute:break
        path=Path("tiny.cnf");build(dict(words=words,q=q,n=n),path,limit)
        rc=execute(out/f"tiny-{j}",[str(Path("solver/bin/cadical").resolve()),str(path)],30)
        assert rc==(10 if brute else 20)
        hist[str(rc)]+=1
    assert set(hist)=={"10","20"}
    print(json.dumps(hist))

def summary():
    rows=json.loads(Path("inputs/plan.json").read_bytes());results=[]
    for j,r in enumerate(rows):
        dirs=list(Path("briefs").glob(f"quotient-brief-{j}-*"));assert len(dirs)==1
        d=json.loads((dirs[0]/"result.json").read_bytes());assert d["index"]==j and (d["q"],d["n"])==(r["q"],r["n"])
        if d["status"]=="SAT":
            assert d["solver_exit"]==10
            w=[[d["classes"][v[p]] for p in refs] for v,refs in zip(r["words"],d["positions"],strict=True)]
            assert all(s==sorted(set(s)) and len(s)==r["n"] for s in d["positions"])
            assert w==d["words"] and len(set.union(*map(set,w)))==r["q"] and checked(w)==d["lcs"]
        elif d["status"]=="UNSAT":assert d["solver_exit"]==20 and d["verify_exit"]==0
        else:assert d["status"]=="UNKNOWN"
        results.append(d)
    Path("evidence/results.json").write_text(json.dumps(results)+"\n")
    print(json.dumps(dict(total=len(rows),statuses=Counter(r["status"] for r in results),witnesses=[(r["q"],r["n"]) for r in results if r["status"]=="SAT"])))

if __name__=="__main__":
    if sys.argv[1]=="plan":
        rows=cases();Path("evidence/plan.json").write_text(json.dumps(rows)+"\n")
        print(json.dumps(list(range(len(rows)))))
    elif sys.argv[1]=="selftest":selftest()
    elif sys.argv[1]=="summary":summary()
    else:
        assert sys.argv[1]=="solve"
        run(int(sys.argv[2]))
