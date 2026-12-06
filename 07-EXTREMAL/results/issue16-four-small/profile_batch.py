"""One exact word-order CNF for a disjunction of complete four-row multiplicity profiles."""
from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path
import sys
import tempfile

from four_orders import bit_lcs, split_columns

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"issue16-three"))
from endpoint_cnf import Formula,Row,binary,neg
from experiment import compress,execute


def counts_and_orders(f,inputs):
    q=len(inputs[0])
    assert all(len(cols)==q for cols in inputs)
    maxima=[[max(c[j][r] for c in inputs) for j in range(q)] for r in range(4)]
    rows=[Row(counts,f) for counts in maxima]
    selected=[f.var() for cols in inputs]
    f.clause(*selected)
    flags=[]
    for r,row in enumerate(rows):
        active={}
        for j,max_count in enumerate(maxima[r]):
            least=min(c[j][r] for c in inputs)
            for i in range(max_count):
                active[j,i]=True if i<least else f.var()
                if i:
                    f.clause(neg(active[j,i]),active[j,i-1])
            for take,c in zip(selected,inputs):
                count=c[j][r]
                if count:
                    f.clause(-take,active[j,count-1])
                if count<max_count:
                    f.clause(-take,neg(active[j,count]))
        flags.append(active)
        row.linear(f)
        for a,b in combinations(row.events,2):
            if a[0]==b[0]:
                continue
            # The inactive suffix is appended in fixed event order. This gives
            # every actual word a canonical extension to the maximum counts.
            ab=row.lt(a,b)
            f.clause(neg(active[a]),active[b],ab)
            f.clause(active[a],neg(active[b]),neg(ab))
            f.clause(active[a],active[b],ab)
    return rows,flags,selected,maxima


def pair_heights(f,rows,flags,maxima,r,s):
    left,right=rows[r],rows[s]
    heights={}
    present={}
    for j,aa in enumerate(maxima[r]):
        bb=maxima[s][j]
        for i,t in product(range(aa),range(bb)):
            a,b=(j,i),(j,t)
            x,y=flags[r][a],flags[s][b]
            if x is True:
                w=y
            elif y is True:
                w=x
            else:
                w=f.var()
                f.clause(-w,x)
                f.clause(-w,y)
                f.clause(neg(x),neg(y),w)
            present[a,b]=w
            lo=1+min(i,t)
            h=[True if k<=lo else False if k>4 else f.var() for k in range(1,6)]
            heights[a,b]=h
            for k in range(1,4):
                f.clause(neg(h[k]),h[k-1])
            for d in range(1,min(aa-i,bb-t)):
                f.clause(neg(flags[r][j,i+d]),neg(flags[s][j,t+d]),neg(h[4-d]))
    for (a,b),h in heights.items():
        for (c,d),later in heights.items():
            if a==c or b==d:
                continue
            x,y=left.lt(a,c),right.lt(b,d)
            if x is False or y is False:
                continue
            for k in range(4):
                f.clause(neg(present[c,d]),neg(x),neg(y),neg(h[k]),later[k+1])


def binary_shadows(f,inputs,rows,flags,maxima):
    for a,b in combinations(range(len(inputs[0])),2):
        owners=[[f.var() for _ in range(32)] for row in rows]
        for r,row in enumerate(rows):
            allowed=set((c[a][r],c[b][r]) for c in inputs)
            choices=[]
            for ca,cb in sorted(allowed):
                for w in binary(ca,cb):
                    lit=f.var()
                    choices.append(lit)
                    for j,count in ((a,ca),(b,cb)):
                        if count:
                            f.clause(-lit,flags[r][j,count-1])
                        if count<maxima[r][j]:
                            f.clause(-lit,neg(flags[r][j,count]))
                    for order in row.project_literals(a,b,w):
                        f.clause(-lit,order)
                    pats={int("".join(w[i] for i in ix),2) for ix in combinations(range(len(w)),5)}
                    for p in sorted(pats):
                        f.clause(-lit,owners[r][p])
            f.clause(*choices)
        for p in range(32):
            for r,s in combinations(range(4),2):
                f.clause(-owners[r][p],-owners[s][p])


def encode(inputs,path):
    with tempfile.TemporaryFile("w+b") as body:
        f=Formula(body)
        rows,flags,selected,maxima=counts_and_orders(f,inputs)
        for r,s in combinations(range(4),2):
            pair_heights(f,rows,flags,maxima,r,s)
        binary_shadows(f,inputs,rows,flags,maxima)
        with path.open("wb") as out:
            out.write(f"p cnf {f.nvars} {f.nclauses}\n".encode())
            body.seek(0)
            while block:=body.read(1<<20):
                out.write(block)
    return rows,flags,selected


def solve(lines,bin_dir,out,seconds):
    out.mkdir(parents=True)
    inputs=list(map(split_columns,lines))
    path=out/"instance.cnf"
    proof=out/"solver.drat"
    rows,active,selected=encode(inputs,path)
    rc=execute(out/"solver",[str((bin_dir/"cadical").resolve()),"-t",str(seconds),str(path),str(proof)],seconds+15)
    result=dict(profiles=lines,exit=rc,status="UNKNOWN")
    if rc==20:
        check=execute(out/"verify",[str((bin_dir/"drat-trim").resolve()),str(path),str(proof),"-t","600"],615)
        result["proof_exit"]=check
        if check==0 and "s VERIFIED" in (out/"verify.stdout").read_text():
            result["status"]="UNSAT"
    elif rc==10:
        assignments={}
        for line in (out/"solver.stdout").read_text().splitlines():
            if line.startswith("v "):
                assignments.update((abs(v),v>0) for v in map(int,line[2:].split()) if v)
        ids=[i for i,v in enumerate(selected) if assignments[v]]
        assert len(ids)==1 or all(inputs[j]==inputs[ids[0]] for j in ids)
        chosen=inputs[ids[0]]
        words=[]
        for r,row in enumerate(rows):
            sequence=[ord(ch)-48 for ch in row.read(assignments)]
            w=sequence[:sum(c[r] for c in chosen)]
            assert all(w.count(j)==c[r] for j,c in enumerate(chosen))
            words.append(w)
        lcs=[bit_lcs(u,v) for u,v in combinations(words,2)]
        assert max(lcs)<=4
        result.update(status="SAT",witness_profile=lines[ids[0]],words=words,lcs=lcs)
    elif rc not in (0,124):
        raise RuntimeError(f"unexpected solver exit {rc}")
    result["instance"]=compress(path,True)
    if proof.exists():
        result["proof"]=compress(proof,rc==20)
    (out/"decision.json").write_text(json.dumps(result)+"\n")
    return result
