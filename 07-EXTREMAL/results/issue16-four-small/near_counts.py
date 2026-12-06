"""Explore near-optimal four-row multiplicities by exact Hall cuts, without imposing word orders.

Optional hosted dependency: ortools. Every accepted table is only a necessary frequency table.
"""

import argparse
from collections import Counter
from itertools import combinations, product
import json
from pathlib import Path
import sys
import time
from charge_lp import rank
from dense_counts import binary_ok
from shifted_layers import archived


def main():
    from ortools.sat.python import cp_model
    arg=argparse.ArgumentParser(description=__doc__)
    arg.add_argument('source',type=Path)
    arg.add_argument('q',type=int)
    arg.add_argument('n',type=int)
    arg.add_argument('--seconds',type=int,default=240)
    arg.add_argument('--rounds',type=int,default=200)
    arg.add_argument('--workers',type=int,default=2)
    arg.add_argument('--new-q20-cut',action='store_true')
    args=arg.parse_args()
    sys.path.insert(0,str(args.source.resolve()))
    from q9_search import canonical, embedding, fmt, profile
    q,n=args.q,args.n
    faces=tuple(combinations(range(4),3))
    model=cp_model.CpModel()
    names={}
    bounds={}
    projected={}
    costs={}
    # Consequences of the two proven four-row duals and of the baseline net-excess dual.
    # Any single positive slack cannot exceed the slack of the entire proposed table.
    budgets=(70*q+360-32*n, 50*q+328-24*n, 32*q+256-16*n)
    for c in product(range(5),repeat=4):
        p=tuple(tuple(c[i] for i in face) for face in faces)
        z=tuple(map(rank,p))
        h=tuple(tuple(max(0,sum(v)-8-j) for v in p) for j in range(4))
        penalties=(70+sum(z)+2*sum(h[1])+2*sum(h[2])-8*sum(c),
                   50+sum(z)+2*sum(h[1])-6*sum(c),32+sum(z)-4*sum(c))
        if min(penalties)<0:
            raise ValueError(f'invalid claimed dual at {c}')
        cap=min([q]+[b//d for b,d in zip(budgets,penalties) if d>0]
                +[64//v for v in z if v]
                +[(4-j)**2//v for j,row in enumerate(h) for v in row if v])
        if cap<=0:
            continue
        label=''.join(map(str,c))
        names[c]=model.new_int_var(0,cap,'x'+label)
        bounds[c]=cap
        projected[c]=p
        costs[c]=(z,h,penalties)
    model.add(sum(names.values())==q)
    for i in range(4):
        model.add(sum(c[i]*v for c,v in names.items())==n)
    for i in range(4):
        model.add(sum(costs[c][0][i]*v for c,v in names.items())<=64)
        for j in range(4):
            model.add(sum(costs[c][1][j][i]*v for c,v in names.items())<=(4-j)**2)
        model.add(sum(v for c,v in names.items() if sum(projected[c][i])>=11)<=3)
    for j,budget in enumerate(budgets):
        model.add(sum(costs[c][2][j]*v for c,v in names.items())<=budget)

    # With at most six units of the first dual slack, at least one face has both
    # h1=9 and h2=4. Its five >=10-copy columns are uniquely 244,244,344,344,444.
    # Relabel the four rows so that this face is 012 and the common short row is 0.
    if 0<=budgets[0]<8:
        primary={(2,4,4):2,(3,4,4):2,(4,4,4):1}
        for p in product(range(5),repeat=3):
            if sum(p)>=10:
                model.add(sum(v for c,v in names.items() if projected[c][0]==p)==primary.get(p,0))

    old=archived(args.source/'evidence',8)
    oldp={canonical(profile(key)):key for key in old}
    if args.new_q20_cut:
        key='144 244 244 344 344 444 412 421'
        oldp[canonical(profile(key))]=key
    minimal={}
    for k in sorted(oldp,key=lambda p:(len(p),sum(map(sum,p)),p)):
        if not any(embedding(m,k) for m in minimal):
            minimal[k]=oldp[k]
    print(json.dumps({'q':q,'n':n,'column_types':len(names),'slack_budgets':budgets,
                      'old_minimal':len(minimal)}),flush=True)

    seen_cuts=set()
    threshold={}
    starts=time.monotonic()

    def reject_pattern(key,domains):
        domains=tuple(sorted(map(tuple,domains)))
        if domains in seen_cuts:
            raise RuntimeError('returned a previously excluded embedding')
        seen_cuts.add(domains)
        # Hall: the pattern has *no* injection iff at least one nonempty subset S
        # has fewer than |S| copies in the union of its acceptable column types.
        strongest={}
        for m in range(1,1<<len(domains)):
            union=tuple(sorted({t for i,ts in enumerate(domains) if m>>i&1 for t in ts}))
            k=m.bit_count()
            strongest[union]=max(k,strongest.get(union,0))
        choices=[]
        for union,k in strongest.items():
            if (union,k) not in threshold:
                y=model.new_bool_var('under'+str(len(threshold)))
                model.add(sum(names[c] for c in union)<k).only_enforce_if(y)
                threshold[union,k]=y
            choices.append(threshold[union,k])
        model.add_bool_or(choices)
        return key

    for it in range(1,args.rounds+1):
        left=args.seconds-(time.monotonic()-starts)
        if left<=0: break
        solver=cp_model.CpSolver()
        solver.parameters.max_time_in_seconds=left
        solver.parameters.num_search_workers=args.workers
        state=solver.solve(model)
        if state not in (cp_model.OPTIMAL,cp_model.FEASIBLE):
            print(json.dumps({'round':it,'status':solver.status_name(state),'hall_cuts':len(seen_cuts)}),flush=True)
            return
        all_cols=tuple(c for c,v in names.items() for _ in range(solver.value(v)))
        violations=[]
        for c,d in combinations(all_cols,2):
            pair=tuple(sorted(zip(c,d)))
            if not binary_ok(pair):
                domains=((c,),(d,))
                if tuple(sorted(domains)) not in seen_cuts:
                    violations.append(reject_pattern('binary-'+''.join(map(str,c))+'-'+''.join(map(str,d)),domains))
        for fi,face in enumerate(faces):
            actual=tuple(projected[c][fi] for c in all_cols)
            for k,source in minimal.items():
                inject=embedding(k,actual)
                if not inject: continue
                perm,ids=inject
                # big[p[r]] >= small[r] in each of the three coordinates.
                domains=[tuple(c for c in names if all(projected[c][fi][perm[r]]>=a[r] for r in range(3))) for a in k]
                if tuple(sorted(map(tuple,domains))) not in seen_cuts:
                    violations.append(reject_pattern({'face':face,'source':source,'permutation':perm},domains))
        print(json.dumps({'round':it,'table':dict(Counter(''.join(map(str,c)) for c in all_cols)),
                          'new_hall_cuts':violations,'hall_cuts':len(seen_cuts)}),flush=True)
        if not violations:
            print(json.dumps({'status':'RELAXATION_SAT','q':q,'n':n}),flush=True)
            return
    print(json.dumps({'status':'UNKNOWN','hall_cuts':len(seen_cuts)}),flush=True)


if __name__=='__main__':
    main()
