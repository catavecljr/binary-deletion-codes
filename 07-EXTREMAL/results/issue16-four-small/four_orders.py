"""Exact occurrence-order CNF for four words of prescribed column multiplicities."""
from collections import Counter
from itertools import combinations, permutations
import json
from pathlib import Path
import sys
import tempfile

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"issue16-three"))
from endpoint_cnf import Formula, Row, binary, compatible
from formula import heights
from experiment import compress, execute


def split_columns(text):
    columns = tuple(tuple(map(int,col)) for col in text.split())
    assert columns and all(len(c)==4 and max(c)<=4 for c in columns)
    return columns


def symmetry(f, cols, rows):
    for i,j in combinations(range(len(cols)),2):
        if cols[i] == cols[j]:
            s = next(s for s in range(4) if cols[i][s])
            f.clause(rows[s].lt((i,0),(j,0)))
    unique = [i for i,col in enumerate(cols) if cols.count(col)==1]
    for i,j in combinations(unique,2):
        for s,row in enumerate(rows):
            if cols[i][s] and cols[j][s]:
                f.clause(row.lt((i,0),(j,0)),row.lt((i,cols[i][s]-1),(j,cols[j][s]-1)))
                return


def projected(f,cols,rows):
    for i,j in combinations(range(len(cols)),2):
        domains=[]
        for s,row in enumerate(rows):
            choices={}
            for word in binary(cols[i][s],cols[j][s]):
                selected=f.var()
                choices[word]=selected
                for order in row.project_literals(i,j,word):
                    f.clause(-selected,order)
            f.clause(*choices.values())
            domains.append(choices)
        for a,b in permutations(range(4),2):
            for word,selected in domains[a].items():
                allowed=[v for y,v in domains[b].items() if compatible(word,y)]
                if len(allowed)!=len(domains[b]):
                    f.clause(-selected,*allowed)


def write(cols,path):
    with tempfile.TemporaryFile("w+b") as body:
        f=Formula(body)
        rows=[Row(counts,f) for counts in zip(*cols)]
        symmetry(f,cols,rows)
        for row in rows:
            row.linear(f)
        for a,b in combinations(range(4),2):
            heights(f,rows,cols,a,b)
        projected(f,cols,rows)
        with path.open("wb") as out:
            out.write(f"p cnf {f.nvars} {f.nclauses}\n".encode("ascii"))
            body.seek(0)
            while chunk:=body.read(1<<20):
                out.write(chunk)
    return rows


def bit_lcs(u,v):
    mask={}
    for i,x in enumerate(v):
        mask[x]=mask.get(x,0)|(1<<i)
    score=0
    for x in u:
        z=score|mask.get(x,0)
        score=z & ~(z-((score<<1)|1))
    return score.bit_count()


def restore(cols,words):
    dense=[i for i,c in enumerate(cols) if sum(x>0 for x in c)>=3]
    rows=[[dense[ord(c)-48] for c in w] for w in words]
    left=[[] for _ in rows]
    right=[[] for _ in rows]
    for j,c in enumerate(cols):
        members=[i for i,x in enumerate(c) if x]
        if 1<=len(members)<=2:
            i=members[0]
            left[i].extend([j]*c[i])
            if len(members)==2:
                i=members[1]
                right[i].extend([j]*c[i])
    full=[left[i]+w+right[i][::-1] for i,w in enumerate(rows)]
    for i,w in enumerate(full):
        counts=Counter(w)
        assert all(counts[j]==c[i] for j,c in enumerate(cols))
    pairs=[bit_lcs(u,v) for u,v in combinations(full,2)]
    assert max(pairs)<=4
    return full,pairs


def solve(text,bin_dir,out,seconds):
    cols=split_columns(text)
    core=tuple(c for c in cols if sum(x>0 for x in c)>=3)
    out.mkdir(parents=True)
    if not core:
        words,lcs=restore(cols,[""]*4)
        result=dict(profile=text,status="SAT",words=words,lcs=lcs,rule="edge-only")
    else:
        instance=out/"instance.cnf"
        proof=out/"solver.drat"
        rows=write(core,instance)
        command=[str((bin_dir/"cadical").resolve()),"-t",str(seconds),str(instance),str(proof)]
        rc=execute(out/"solver",command,seconds+15)
        result=dict(profile=text,exit=rc,status="UNKNOWN")
        if rc==10:
            model={}
            for line in (out/"solver.stdout").read_text().splitlines():
                if line.startswith("v "):
                    for literal in map(int,line[2:].split()):
                        if literal:
                            model[abs(literal)]=literal>0
            words,lcs=restore(cols,[r.read(model) for r in rows])
            result.update(status="SAT",words=words,lcs=lcs)
        elif rc==20:
            verify=execute(out/"verify",[str((bin_dir/"drat-trim").resolve()),str(instance),str(proof),"-t","300"],310)
            result["proof_exit"]=verify
            if verify==0 and "s VERIFIED" in (out/"verify.stdout").read_text():
                result["status"]="UNSAT"
        elif rc not in (0,124):
            raise RuntimeError(f"unexpected CaDiCaL exit {rc}")
        result["instance"]=compress(instance,True)
        if proof.exists():
            result["proof"]=compress(proof,rc==20)
    (out/"decision.json").write_text(json.dumps(result)+"\n",encoding="ascii")
    return result
