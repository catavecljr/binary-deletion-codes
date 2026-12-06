"""Replay near-optimal count cuts as an independent CNF, using one-hot threshold sums."""
from itertools import combinations, product
from pathlib import Path
import argparse
import hashlib
import json
import sys
import tempfile


def threshold_sum(f, weights, limit):
    # After each unary variable, b[t] is precisely 'partial sum >= t'.
    # Truncate at the largest threshold consumed by the calling constraint.
    row=[True]+[False]*limit
    for var,weight in weights:
        if weight<=0:
            continue
        new=[True]
        for t in range(1,limit+1):
            old=row[t]
            lo=row[max(0,t-weight)]
            if old is True or lo is False or old==lo and type(old) is type(lo):
                new.append(old)
                continue
            if old is False and lo is True:
                new.append(var)
                continue
            v=f.var()
            f.clause(neg(old),v)
            f.clause(-var,neg(lo),v)
            f.clause(-v,old,var)
            f.clause(-v,old,lo)
            new.append(v)
        row=new
    return row


def near_q21(obstructions,ledger,output):
    from charge_lp import rank
    from dense_counts import binary_ok
    from q9_search import canonical,profile
    from shifted_layers import archived
    q,n=21,57
    faces=tuple(combinations(range(4),3))
    budgets=(70*q+360-32*n,50*q+328-24*n,32*q+256-16*n)
    assert budgets==(6,10,16)
    params={}
    for c in product(range(5),repeat=4):
        ps=tuple(tuple(c[r] for r in face) for face in faces)
        ranks=tuple(map(rank,ps))
        h=tuple(tuple(max(0,sum(p)-8-j) for p in ps) for j in range(4))
        cost=(70+sum(ranks)+2*sum(h[1])+2*sum(h[2])-8*sum(c),
              50+sum(ranks)+2*sum(h[1])-6*sum(c),32+sum(ranks)-4*sum(c))
        assert min(cost)>=0
        cap=min([q]+[b//w for b,w in zip(budgets,cost) if w>0]+
                [64//v for v in ranks if v>0]+[(4-j)**2//v for j,hs in enumerate(h) for v in hs if v>0])
        if cap:
            params[c]=(cap,ps,ranks,h,cost)
    assert len(params)==214
    archived_inputs={canonical(profile(k)) for k in archived(obstructions/'evidence',8)}
    extra=canonical(profile('144 244 244 344 344 444 412 421'))
    # The single extra negative is the replayed q=20 face (PR #22).
    archived_inputs.add(extra)
    assert hashlib.sha256(ledger.read_bytes()).hexdigest()=='eb4cb298a01b6bee71692f744b575917e51ca6717e21566fa1b360881494fddb'
    trace=[json.loads(line) for line in ledger.read_text().splitlines()]
    assert trace[0]['q']==q and trace[0]['n']==n and trace[-1]['status']=='INFEASIBLE'
    cuts=[i for row in trace for i in row.get('new_hall_cuts',())]
    assert len(cuts)==258
    with tempfile.TemporaryFile('w+b') as buf:
        f=Formula(buf)
        copies={c:[f.var() for _ in range(p[0])] for c,p in params.items()}
        for v in copies.values():
            for small,large in zip(v,v[1:]):
                f.clause(-large,small)

        def bound(fn,k,equal=False):
            items=((v,fn(c)) for c in copies for v in copies[c] if fn(c))
            bits=threshold_sum(f,items,k+1)
            f.clause(neg(bits[k+1]))
            if equal:
                f.clause(bits[k])

        bound(lambda c:1,q,True)
        for i in range(4):
            bound(lambda c:c[i],n,True)
            bound(lambda c:params[c][2][i],64)
            for j in range(4):
                bound(lambda c:params[c][3][j][i],(4-j)**2)
            bound(lambda c:int(sum(params[c][1][i])>=11),3)
        for j,budget in enumerate(budgets):
            bound(lambda c:params[c][4][j],budget)
        # At least one face attains h1=9 and h2=4. The q20 primary ledger
        # permits a relabeling making its short coordinate the first one.
        primary={(2,4,4):2,(3,4,4):2,(4,4,4):1}
        for p in product(range(5),repeat=3):
            if sum(p)>=10:
                bound(lambda c:int(c[:3]==p),primary.get(p,0),True)
        cached={}
        for cut in cuts:
            if isinstance(cut,str):
                tag,first,second=cut.split('-')
                cols=tuple(tuple(map(int,s)) for s in (first,second))
                assert tag=='binary' and not binary_ok(tuple(sorted(zip(*cols))))
                domains=[{c} for c in cols]
            else:
                face=tuple(cut['face']); perm=cut['permutation']
                core=canonical(profile(cut['source']))
                assert face in faces and sorted(perm)==list(range(3)) and core in archived_inputs
                domains=[{c for c in copies if all(a[j]<=c[face[perm[j]]] for j in range(3))} for a in core]
            strongest={}
            for mask in range(1,1<<len(domains)):
                union=tuple(sorted(set().union(*(d for i,d in enumerate(domains) if mask>>i&1))))
                strongest[union]=max(strongest.get(union,0),mask.bit_count())
            witnesses=[]
            for union,minimum in strongest.items():
                key=(union,minimum)
                if key not in cached:
                    xs=((v,1) for c in union for v in copies[c])
                    cached[key]=neg(threshold_sum(f,xs,minimum)[minimum])
                witnesses.append(cached[key])
            f.clause(*witnesses)
        with output.open('wb') as out:
            out.write(f'p cnf {f.nvars} {f.nclauses}\n'.encode('ascii'))
            buf.seek(0)
            while data:=buf.read(1<<20):
                out.write(data)
    with output.open('rb') as data:
        digest=hashlib.file_digest(data,'sha256').hexdigest()
    print(json.dumps(dict(q=q,n=n,types=len(params),hall_cuts=len(cuts),variables=f.nvars,clauses=f.nclauses,sha256=digest)))


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('four',type=Path)
    ap.add_argument('three',type=Path)
    ap.add_argument('ledger',type=Path)
    ap.add_argument('cnf',type=Path)
    opt=ap.parse_args()
    sys.path[:0]=[str(opt.four),str(opt.three)]
    from endpoint_cnf import Formula,neg
    near_q21(opt.three,opt.ledger,opt.cnf)
