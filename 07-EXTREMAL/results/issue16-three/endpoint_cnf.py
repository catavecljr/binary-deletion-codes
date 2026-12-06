"""Exact SAT encoding for three words of prescribed multiplicities and pairwise LCS <= 4.

python -B endpoint_cnf.py --profile "443 443 334 334" --cnf shard.cnf --parts 4 --part 0
python -B endpoint_cnf.py --profile "443 443 334 334" --model solver.out

Use all part numbers 0..parts-1 for an exhaustion argument. External SAT proofs
must be checked against the exact corresponding DIMACS file.
"""

import argparse
import hashlib
import itertools
import json
import tempfile
from functools import lru_cache
from pathlib import Path


def lcs(a, b):
    row = [0] * (len(b) + 1)
    for x in a:
        prev, row = row, [0]
        for j,y in enumerate(b):
            row.append(prev[j]+1 if x==y else max(prev[j+1], row[-1]))
    return row[-1]


@lru_cache(None)
def binary(a, b):
    return tuple("".join("0" if j in where else "1" for j in range(a+b))
                 for where in itertools.combinations(range(a+b),a))


@lru_cache(None)
def compatible(a, b):
    return lcs(a,b)<=4


def domain(col1, col2, limit):
    """Complete domain when under cap, otherwise None. Never use a partial table."""
    a,b,c = (binary(i,j) for i,j in zip(col1,col2))
    res = []
    for x in a:
        for y in b:
            if compatible(x,y):
                for z in c:
                    if compatible(x,z) and compatible(y,z):
                        res.append((x,y,z))
                        if len(res)>limit:
                            return None
    return tuple(res)


class Formula:
    def __init__(self, stream):
        self.nvars = self.nclauses = 0
        self.f = stream

    def var(self):
        self.nvars += 1
        return self.nvars

    def clause(self, *lits):
        # Constants have exact type bool. The integer 1 is a valid DIMACS variable.
        if any(x is True for x in lits):
            return
        ll = [str(x) for x in lits if x is not False]
        self.f.write((" ".join(ll) + " 0\n").encode("ascii"))
        self.nclauses += 1


def neg(lit):
    return not lit if type(lit) is bool else -lit


class Row:
    def __init__(self, counts, f):
        self.pos = [[(i,t) for t in range(n)] for i,n in enumerate(counts)]
        self.events = list(itertools.chain.from_iterable(self.pos))
        self.orders = {(a,b):f.var() for a,b in itertools.combinations(self.events,2)
                       if a[0]!=b[0]}

    def lt(self, a, b):
        if a[0]==b[0]:
            return a[1]<b[1]
        return self.orders[a,b] if a<b else -self.orders[b,a]

    def linear(self,f):
        # A tournament is transitive iff it contains no directed triangle.
        for a,b,c in itertools.combinations(self.events,3):
            ab,bc,ac=self.lt(a,b),self.lt(b,c),self.lt(a,c)
            f.clause(neg(ab),neg(bc),ac)
            f.clause(ab,bc,neg(ac))

    def project_literals(self,a,b,w):
        seen = [0,0]
        seq = []
        for bit in w:
            k=int(bit)
            seq.append(((a,b)[k],seen[k]))
            seen[k]+=1
        # Consecutive comparisons force the whole prescribed projection.
        return [self.lt(x,y) for x,y in zip(seq,seq[1:]) if x[0]!=y[0]]

    def read(self,assignment):
        def before(a,b):
            lit=self.lt(a,b)
            if type(lit) is bool:
                return lit
            if abs(lit) not in assignment:
                raise ValueError("partial SAT model omits an order variable")
            return assignment[abs(lit)] == (lit>0)
        pred={a:sum(before(b,a) for b in self.events) for a in self.events}
        if sorted(pred.values())!=list(range(len(pred))):
            raise ValueError("model order is cyclic")
        return "".join(chr(ord("0")+a[0]) for a in sorted(self.events,key=pred.get))


def rank_pair(f, left, right):
    # A match is a pair of occurrences of the very same letter. A common
    # subsequence is exactly a chain in strict product order on these matches.
    pairs=[(a,b) for xs,ys in zip(left.pos,right.pos) for a in xs for b in ys]
    # h[j][k-1] represents height >= k for k from 1 to 5.
    h=[[True,f.var(),f.var(),f.var(),False] for m in pairs]
    for _,two,three,four,_ in h:
        f.clause(-three,two)
        f.clause(-four,three)
    for u,(a,b) in enumerate(pairs):
        for v,(c,d) in enumerate(pairs):
            if a==c or b==d:
                continue
            first,second=left.lt(a,c),right.lt(b,d)
            if first is False or second is False:
                continue
            for k in range(4):
                f.clause(neg(first),neg(second),neg(h[u][k]),h[v][k+1])
    return dict(zip(pairs,h))


def cardinal(f, literals, lo, hi):
    """Truncated unary prefix sum; slot k means that at least k inputs hold."""
    upto=min(len(literals), hi+1)
    old=[True]+[False]*upto
    for i,x in enumerate(literals):
        new=[True]
        for k in range(1,upto+1):
            if k>i+1:
                new.append(False)
                continue
            v=f.var()
            # v iff old[k] or (x and old[k-1])
            f.clause(neg(old[k]),v)
            f.clause(-x,neg(old[k-1]),v)
            f.clause(-v,old[k],x)
            f.clause(-v,old[k],old[k-1])
            new.append(v)
        old=new
    f.clause(old[lo])
    if hi<len(literals):
        f.clause(neg(old[hi+1]))


def rank_cost(col):
    a,b,c=sorted(col)
    if a==0:
        return 0
    if a+b+c>8:
        return a*b
    return b+2*a-2


def rank_budget(f,cols,rows,ranks):
    """Optional clauses from the previously proved M4 rank-cube bound.

    An ordinary feasible triple satisfies all of these with its actual ending
    heights. Sparse letters have empty three-way rank image.
    """
    lower=[rank_cost(c) for c in cols]
    if sum(lower)>64:
        f.clause()
        return
    slack=64-sum(lower)
    used={}
    values=list(itertools.product(range(1,5),repeat=3))
    pair_ids=list(itertools.combinations(range(3),2))
    for a,col in enumerate(cols):
        if not min(col):
            continue
        # Actual ending height is nondecreasing in either occurrence index,
        # since the prefix before a later match contains the earlier prefix.
        for i,j in pair_ids:
            for x,y in itertools.product(rows[i].pos[a],rows[j].pos[a]):
                cur=ranks[i,j][x,y]
                later=[]
                if x[1]+1<col[i]:
                    later.append(ranks[i,j][(a,x[1]+1),y])
                if y[1]+1<col[j]:
                    later.append(ranks[i,j][x,(a,y[1]+1)])
                for z in later:
                    for k in (1,2,3):
                        f.clause(-cur[k],z[k])
        used[a]=[f.var() for t in values]
        for pos in itertools.product(*(r.pos[a] for r in rows)):
            dims=[ranks[i,j][pos[i],pos[j]] for i,j in pair_ids]
            ranges=[]
            for i,j in pair_ids:
                x,y=pos[i][1],pos[j][1]
                lo=1+min(x,y)
                hi=4-min(col[i]-x-1,col[j]-y-1)
                ranges.append(range(lo,hi+1))
            for v in itertools.product(*ranges):
                idx=16*(v[0]-1)+4*(v[1]-1)+v[2]-1
                # Exact heights t mean threshold[t] true and threshold[t+1]
                # false. h[t-1] is the variable for threshold t.
                mismatch=[]
                for dim,t in zip(dims,v):
                    mismatch.extend([neg(dim[t-1]), dim[t]])
                f.clause(*mismatch,used[a][idx])
        cardinal(f,used[a],lower[a],lower[a]+slack)
    for a,b in itertools.combinations(used,2):
        for u,v in zip(used[a],used[b]):
            f.clause(-u,-v)
    return used


def support(f, rows, a, b, options):
    # This table contains ALL feasible binary triples for these two letters,
    # including both global orientations. SAT may choose any one exact triple.
    patterns={}
    for r in range(3):
        for w in sorted({t[r] for t in options}):
            v=f.var()
            patterns[r,w]=v
            for lit in rows[r].project_literals(a,b,w):
                f.clause(-v,lit)
    selectors=[]
    for t in options:
        v=f.var()
        selectors.append(v)
        for r,w in enumerate(t):
            f.clause(-v,patterns[r,w])
    f.clause(*selectors)
    return selectors


def parse_cols(s):
    tokens=s.split()
    if not 1<=len(tokens)<=16 or any(len(c)!=3 or any(x not in "01234" for x in c) for c in tokens):
        raise ValueError("expected 1..16 three-digit columns, digits 0..4")
    return tuple(tuple(map(int,c)) for c in tokens)


def read_model(path):
    vals={}
    sat=False
    for line in path.read_text(encoding="ascii").splitlines():
        s=line.split()
        if s==["s","SATISFIABLE"]:
            sat=True
        if s and s[0]=="v":
            for field in s[1:]:
                n=int(field)
                if n:
                    if abs(n) in vals and vals[abs(n)]!=(n>0):
                        raise ValueError("contradictory model values")
                    vals[abs(n)]=n>0
    if not sat:
        raise ValueError("missing SATISFIABLE result")
    return vals


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--profile",required=True)
    out=ap.add_mutually_exclusive_group(required=True)
    out.add_argument("--cnf",type=Path)
    out.add_argument("--model",type=Path)
    ap.add_argument("--parts",type=int,default=1)
    ap.add_argument("--part",type=int,default=0)
    ap.add_argument("--table-limit",type=int,default=512,
                    help="limit on domain size for optional binary tables; zero disables tables")
    ap.add_argument("--rank-budget",action="store_true",
                    help="add proved local rank costs, order monotonicity and 64-cell disjointness")
    args=ap.parse_args()
    if args.parts<1 or not 0<=args.part<args.parts or args.table_limit<0:
        ap.error("invalid shard or table limit")
    cols=parse_cols(args.profile)
    with tempfile.TemporaryFile("w+b") as body:
        f=Formula(body)
        rows=[Row(counts,f) for counts in zip(*cols)]
        if args.model:
            model=read_model(args.model)
            words=[r.read(model) for r in rows]
            lens=[lcs(x,y) for x,y in itertools.combinations(words,2)]
            if max(lens)>4 or any(tuple(w.count(chr(ord("0")+i)) for w in words)!=c
                                  for i,c in enumerate(cols)):
                raise ValueError("invalid witness")
            print(json.dumps(dict(profile=args.profile,words=words,lcs=lens)))
            return
        for r in rows:
            r.linear(f)
        ranks={(i,j):rank_pair(f,rows[i],rows[j]) for i,j in itertools.combinations(range(3),2)}
        if args.rank_budget:
            rank_budget(f,cols,rows,ranks)

        tables=[]
        if args.table_limit:
            for a,b in itertools.combinations(range(len(cols)),2):
                options=domain(cols[a],cols[b],args.table_limit)
                if options is not None:
                    tables.append((len(options),a,b,options))
        tables.sort()
        anchor=None
        for j,(size,a,b,opts) in enumerate(tables):
            selectors=support(f,rows,a,b,opts)
            if j==0:
                anchor=dict(columns=[a,b],size=size)
                if args.parts>1:
                    indices=list(range(args.part,size,args.parts))
                    f.clause(*(selectors[k] for k in indices))
                    anchor["indices"]=indices
        if args.parts>1 and not tables:
            ap.error("no complete binary table within --table-limit for splitting")

        sha=hashlib.sha256()
        header=f"p cnf {f.nvars} {f.nclauses}\n".encode("ascii")
        with args.cnf.open("wb") as result:
            result.write(header)
            sha.update(header)
            body.seek(0)
            while chunk:=body.read(1024*1024):
                sha.update(chunk)
                result.write(chunk)
        print(json.dumps(dict(profile=args.profile,part=args.part,parts=args.parts,anchor=anchor,
                              tables=len(tables),rank_budget=args.rank_budget,
                              variables=f.nvars,clauses=f.nclauses,
                              sha256=sha.hexdigest())))


if __name__=="__main__":
    main()
