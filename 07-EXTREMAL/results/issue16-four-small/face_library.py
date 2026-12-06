"""Maximize the constructed four-word length over verified three-word seed projections."""
import argparse
from itertools import combinations, permutations
import json
from math import prod
from pathlib import Path
import sys
from zipfile import ZipFile

HERE=Path(__file__).resolve().parent
THREE=HERE.parent/"issue16-small-triples"
sys.path.insert(0,str(THREE))
from witnesses import WORDS
from four_orders import bit_lcs


def records():
    with ZipFile(THREE/"evidence/pr20.zip") as z:
        for name in z.namelist():
            if not name.startswith("inputs/") or not name.endswith("queries.jsonl"):
                continue
            for line in z.open(name):
                rec=json.loads(line)["result"]
                if rec["status"]=="SAT":
                    yield tuple(rec["words"])
    yield from WORDS.values()


def grids():
    for e in range(1,8):
        keep=sorted(sorted(range(-3,4),key=lambda x:(abs(x),x))[:e])
        for split in range(4):
            rows=[[],[],[]]
            for c in keep:
                j=keep.index(c)
                rows[0].extend([j]*4+([e]*split if c==0 else []))
            for c in reversed(keep):
                j=keep.index(c)
                rows[1].extend([j]*4 if c!=0 or not split else [j]*(4-split)+[e]*4)
            for i in range(4):
                for j in range(4):
                    if i-j in keep:
                        if split and i==j:
                            rows[2].append(e)
                        rows[2].append(keep.index(i-j))
            yield tuple("".join(chr(48+c) for c in w) for w in rows)


def seeds():
    lengths={}
    seen=set()
    for words in (*records(),*grids()):
        words=tuple(words)
        if words in seen:
            continue
        seen.add(words)
        labels=sorted(set().union(*map(set,words)))
        assert all(bit_lcs(u,v)<=4 for u,v in combinations(words,2))
        assert all(w.count(c)<=4 for w in words for c in labels)
        for e in range(len(labels)+1):
            for keep in combinations(labels,e):
                subset=set(keep)
                chopped=tuple(tuple(keep.index(c) for c in w if c in subset) for w in words)
                chopped=tuple(sorted(chopped,key=lambda w:(len(w),w)))
                key=(e,tuple(map(len,chopped)))
                lengths.setdefault(key,chopped)
    # More than one labelling of a local alphabet never improves its length vector.
    # Pareto deletion also allows replacing a seed by a cheaper dominating seed.
    chosen=[]
    for (e,v),words in sorted(lengths.items(),key=lambda item:(item[0][0],tuple(-x for x in item[0][1]))):
        if any(prev<=e and all(x>=y for x,y in zip(w,v)) for prev,w,_ in chosen):
            continue
        chosen.append((e,v,words))
    options=[]
    for e,v,words in chosen:
        distinct={}
        for p in permutations(range(3)):
            row=tuple(words[i] for i in p)
            distinct.setdefault(tuple(map(len,row)),row)
        options.extend((e,row) for row in distinct.values())
    return options


def optimum(q,options,seconds):
    from ortools.sat.python import cp_model
    model=cp_model.CpModel()
    choices={}
    sizes=[[] for _ in range(4)]
    alphabet=[]
    face_sizes=[]
    for miss in range(4):
        face=[i for i in range(4) if i!=miss]
        selected=[model.NewBoolVar(f"f{miss}_{j}") for j in range(len(options))]
        model.Add(sum(selected)==1)
        choices[miss]=selected
        face_sizes.append(sum(e*v for (e,_),v in zip(options,selected)))
        for var,(e,ws) in zip(selected,options):
            alphabet.append(e*var)
            for i,w in zip(face,ws):
                sizes[i].append(len(w)*var)
    for left,right in zip(face_sizes,face_sizes[1:]):
        model.Add(left<=right)
    edges={}
    for i,j in combinations(range(4),2):
        var=model.NewIntVar(0,q,f"e{i}_{j}")
        edges[i,j]=var
        alphabet.append(var)
        sizes[i].append(4*var)
        sizes[j].append(4*var)
    model.Add(sum(alphabet)<=q)
    n=model.NewIntVar(0,4*q,"length")
    for pieces in sizes:
        model.Add(sum(pieces)>=n)
    model.Maximize(n)
    solver=cp_model.CpSolver()
    solver.parameters.num_search_workers=4
    solver.parameters.random_seed=16
    solver.parameters.max_time_in_seconds=seconds
    status=solver.Solve(model)
    if status not in (cp_model.OPTIMAL,cp_model.FEASIBLE):
        return dict(q=q,status=solver.StatusName(status))
    length=solver.Value(n)
    labels=0
    blocks=[[] for _ in range(4)]
    used=[]
    for miss,sel in choices.items():
        j=next(i for i,var in enumerate(sel) if solver.Value(var))
        e,ws=options[j]
        face=[i for i in range(4) if i!=miss]
        used.append(dict(omitted=miss,alphabet=e,lengths=list(map(len,ws))))
        for i,w in zip(face,ws):
            key=prod(i-other for other in face if i!=other)
            blocks[i].append((key,[labels+x for x in w]))
        labels+=e
    rows=[sum((w for _,w in sorted(b)),[]) for b in blocks]
    used_edges={}
    for (i,j),var in edges.items():
        count=solver.Value(var)
        if count:
            used_edges[f"{i}{j}"]=count
        for _ in range(count):
            rows[i]=[labels]*4+rows[i]
            rows[j]+=[labels]*4
            labels+=1
    rows=[w[:length] for w in rows]
    lcs=[bit_lcs(a,b) for a,b in combinations(rows,2)]
    assert labels<=q and all(len(w)==length and all(w.count(x)<=4 for x in set(w)) for w in rows)
    assert max(lcs)<=4
    return dict(q=q,n=length,status=solver.StatusName(status),alphabet=labels,faces=used,
                edges=used_edges,words=rows,lcs=lcs)


if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("q",nargs="+",type=int)
    ap.add_argument("--seconds",type=int,default=30)
    args=ap.parse_args()
    choices=seeds()
    print(json.dumps(dict(oriented_seed_count=len(choices))),flush=True)
    for q in args.q:
        print(json.dumps(optimum(q,choices,args.seconds)),flush=True)
