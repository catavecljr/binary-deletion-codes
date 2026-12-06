"""Exact four-word LCS feasibility for a prescribed ordered occurrence profile.

Each JSON input is a list of four-row multiplicity columns, one per letter.
Use --cnf problem.cnf (a SAT solver reads DIMACS) and/or --model model.txt
(signed assignments prefixed by v, as in CaDiCaL). Decoding verifies the words.
"""
from argparse import ArgumentParser
from collections import Counter
from itertools import combinations, product
import json
from pathlib import Path


class Formula:
    def __init__(self):
        self.variables = 0
        self.clauses = []

    def new(self):
        self.variables += 1
        return self.variables


def encode(profile):
    if not profile or any(len(v)!=4 or any(type(x)!=int or not 0<=x<=3 for x in v) for v in profile):
        raise ValueError("each letter requires four integer counts in [0,3]")
    f = Formula()
    rows = [[(a,h) for a,v in enumerate(profile) for h in range(v[i])] for i in range(4)]
    order = [{(a,b):f.new() for a,b in combinations(row,2)} for row in rows]

    def earlier(i,a,b):
        return order[i][a,b] if a<b else -order[i][b,a]

    for i,row in enumerate(rows):
        for a,b in combinations(row,2):
            if a[0] == b[0]:
                f.clauses.append([earlier(i,a,b)])
        for a,b,c in combinations(row,3):
            ab,bc,ac = earlier(i,a,b),earlier(i,b,c),earlier(i,a,c)
            f.clauses.extend(([-ab,-bc,ac],[ab,bc,-ac]))
    # Equal ordered multiplicities leave their labels interchangeable.
    seen = {}
    for a,v in enumerate(profile):
        shape=tuple(v)
        if shape in seen and any(v):
            i=next(t for t,n in enumerate(v) if n)
            f.clauses.append([earlier(i,(seen[shape],0),(a,0))])
        seen[shape]=a

    for i,j in combinations(range(4),2):
        matches = [(a,b) for a,b in product(rows[i],rows[j]) if a[0]==b[0]]
        rank = {}
        for p in matches:
            lo,hi=f.new(),f.new()
            rank[p]=lo,hi  # thresholds rank >= 2 and rank >= 3
            f.clauses.append([-hi,lo])
            (a,h),(_,k)=p
            minimum=1+min(h,k)
            maximum=3-min(profile[a][i]-1-h,profile[a][j]-1-k)
            for level,bit in ((2,lo),(3,hi)):
                if level<=minimum:
                    f.clauses.append([bit])
                elif level>maximum:
                    f.clauses.append([-bit])
        for p,q in combinations(matches,2):
            if p[0]==q[0] or p[1]==q[1]:
                continue
            o1,o2=earlier(i,p[0],q[0]),earlier(j,p[1],q[1])
            for x,y,s,t in ((p,q,o1,o2),(q,p,-o1,-o2)):
                lx,hx=rank[x]
                ly,hy=rank[y]
                f.clauses.extend(([-s,-t,ly],[-s,-t,-lx,hy],[-s,-t,-hx]))
    return f,rows,order


def decode(profile,rows,order,path):
    truth = set()
    for line in path.read_text().splitlines():
        fields=line.split()
        if fields and fields[0]=='v':
            truth.update(int(z) for z in fields[1:] if int(z)>0)
    return decode_assignment(profile,rows,order,truth)


def decode_assignment(profile,rows,order,truth):
    words=[]
    for i,row in enumerate(rows):
        position=Counter()
        for (a,b),var in order[i].items():
            position[b if var in truth else a] += 1
        if sorted(position[a] for a in row)!=list(range(len(row))):
            raise ValueError("incomplete or inconsistent model")
        words.append([a for a,h in sorted(row,key=position.__getitem__)])
    for a,v in enumerate(profile):
        assert [w.count(a) for w in words] == v
    seq = [set(combinations(w,4)) for w in words]
    assert not any(x&y for x,y in combinations(seq,2))
    return words


def main():
    ap=ArgumentParser(description=__doc__)
    ap.add_argument("profile",type=Path)
    ap.add_argument("--cnf",type=Path)
    ap.add_argument("--model",type=Path)
    args=ap.parse_args()
    profile=json.loads(args.profile.read_text(encoding="utf-8-sig"))
    f,rows,order=encode(profile)
    if args.cnf:
        with args.cnf.open("w",encoding="ascii",newline="\n") as out:
            print(f"p cnf {f.variables} {len(f.clauses)}",file=out)
            for clause in f.clauses:
                print(*clause,0,file=out)
    report=dict(letters=len(profile),lengths=list(map(len,rows)),
                variables=f.variables,clauses=len(f.clauses))
    if args.model:
        report["words"]=decode(profile,rows,order,args.model)
    print(json.dumps(report))

if __name__ == "__main__":
    main()
