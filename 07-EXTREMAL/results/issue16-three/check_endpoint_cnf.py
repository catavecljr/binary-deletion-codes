"""Exercise the exact rank encoding with known word orders, independently of a SAT engine."""
import io
import itertools
import json
import random

from endpoint_cnf import Formula, Row, lcs, rank_budget, rank_pair


def unit_consistent(clauses, assumptions):
    """Under fixed orders, rank constraints are forward chain implications."""
    truth = set(assumptions)
    if any(-x in truth for x in truth):
        return False
    while True:
        forced=set()
        for clause in clauses:
            if any(x in truth for x in clause):
                continue
            unassigned=[x for x in clause if -x not in truth]
            if not unassigned:
                return False
            if len(unassigned)==1:
                forced.add(unassigned[0])
        if any(-x in forced or -x in truth for x in forced):
            return False
        if not forced:
            return True
        truth.update(forced)


def check(cols, triples):
    f=Formula(io.BytesIO())
    rows=[Row(counts,f) for counts in zip(*cols)]
    for r in rows:
        r.linear(f)
    for x,y in itertools.combinations(rows,2):
        rank_pair(f,x,y)
    cnf=[list(map(int,s.split()))[:-1] for s in f.f.getvalue().splitlines()]
    answer=[0,0]
    for words in triples:
        fixed=[]
        for r,w in zip(rows,words):
            pos={(a,k):j for a in range(len(cols))
                 for k,j in enumerate(i for i,x in enumerate(w) if x==str(a))}
            fixed.extend(var if pos[a]<pos[b] else -var for (a,b),var in r.orders.items())
        valid=all(lcs(a,b)<=4 for a,b in itertools.combinations(words,2))
        assert unit_consistent(cnf,fixed)==valid
        answer[int(valid)]+=1
    return answer


def main():
    rng=random.Random(916)
    totals=[0,0]
    for cols in (((2,2,2),(3,3,3)),((2,1,2),(1,2,1),(2,2,2))):
        base=["".join(str(i)*c[r] for i,c in enumerate(cols)) for r in range(3)]
        triples=[base]+[["".join(rng.sample(w,len(w))) for w in base] for _ in range(36)]
        x=check(cols,triples)
        totals=[a+b for a,b in zip(totals,x)]
    assert all(totals)
    # Concrete pairwise LCS <=4 fixture. Set every ending-height variable and
    # every rank-image cell to its directly measured value, independently of
    # the unary prefix-sum encoding. Only deterministic counter gates remain.
    words=["00001","00011110","101011"]
    cols=tuple(tuple(w.count(ch) for w in words) for ch in "01")
    f=Formula(io.BytesIO())
    rows=[Row(counts,f) for counts in zip(*cols)]
    ranks={(i,j):rank_pair(f,rows[i],rows[j]) for i,j in itertools.combinations(range(3),2)}
    cells=rank_budget(f,cols,rows,ranks)
    pos=[]
    fixed=[]
    for w,row in zip(words,rows):
        order={(a,k):j for a in range(len(cols))
               for k,j in enumerate(i for i,x in enumerate(w) if x==str(a))}
        fixed.extend(v if order[a]<order[b] else -v for (a,b),v in row.orders.items())
        pos.append(order)
    end={}
    for (i,j),h in ranks.items():
        for (a,b),dim in h.items():
            r=1+lcs(words[i][:pos[i][a]],words[j][:pos[j][b]])
            end[i,j,a,b]=r
            fixed.extend(dim[k] if r>=k+1 else -dim[k] for k in (1,2,3))
    for a,vs in cells.items():
        image=set()
        for p in itertools.product(*(row.pos[a] for row in rows)):
            u,v,w=[end[i,j,p[i],p[j]] for i,j in itertools.combinations(range(3),2)]
            image.add(16*(u-1)+4*(v-1)+w-1)
        fixed.extend(x if i in image else -x for i,x in enumerate(vs))
    assert unit_consistent([list(map(int,s.split()))[:-1] for s in f.f.getvalue().splitlines()],fixed)
    print(json.dumps(dict(fixed_order_infeasible=totals[0], fixed_order_feasible=totals[1],
                          rank_budget_direct_witness=True)))


if __name__=="__main__":
    main()
