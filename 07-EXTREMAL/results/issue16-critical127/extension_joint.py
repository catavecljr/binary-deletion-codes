"""Construct joint occurrence-rank tests with full private matrices or certified rank-box bounds."""
from hashlib import file_digest
from itertools import combinations
from pathlib import Path
from shutil import copyfileobj
import argparse
import json
import subprocess
import tempfile

from extension_rank import collect,high_data,mark,sums
from odd_joint_cnf import Formula,cumulative,neg,ordinary
from projected_price import rank


HERE=Path(__file__).resolve().parent


def thresholds(f,bits,limit=None):
    if limit is None:
        limit=len(bits)
    previous=[True]
    for bit in bits:
        previous=[True]+[f.disj((previous[i] if i<len(previous) else False,f.conj((bit,previous[i-1]))))
                          for i in range(1,min(limit,len(previous))+1)]
    return previous


def cut_type(row,face,table,boxes):
    e=row['pc']+len(face['P'])
    axes=tuple(row['rows'][i]+sum(int(s[i]) for s in face['P']) for i in range(3))
    small=axes.index(15) if e==6 and sorted(axes)==[15,24,24] else -1
    bounds=()
    if face['gap']==0:
        assert all(c in table for c in row['cols'])
        ranges=[]
        for j,box in enumerate(boxes):
            size=box.bit_count()
            lo=max(0,size-sum(table[c][j][1] for c in row['cols']))
            hi=min(size,size-sum(table[c][j][0] for c in row['cols']))
            ranges.append((lo,hi))
        bounds=tuple(ranges)
    return tuple(row['cost']),row['z'],e,small,'444' in row['cols'],bounds


def fixed_ranks(matrices,h,a,b):
    mat=matrices[h,min(a,b),max(a,b)]
    if len({id(d) for d in mat.values()})!=1:
        return None
    return mat[0,0]


def end_conditions(f,face,highs,matrices,choices,guards):
    vertices=face['vertices']
    seven=f.disj(g for t,g in zip(choices,guards) if t[2]==7)
    if face['ell']==face['gap']==0:
        for h,ds in highs:
            if sorted(ds)!=[1,4,4]:
                continue
            a=vertices[ds.index(1)]
            x,y=[v for v in vertices if v!=a]
            p=fixed_ranks(matrices,h,a,x)
            q=fixed_ranks(matrices,h,a,y)
            if p is None or q is None:
                continue
            for i,X in p.items():
                for j,Y in q.items():
                    if (i,j) not in ((1,4),(4,1)):
                        f.clause(neg(seven),neg(X),neg(Y))
    if face['ell']!=1 or face['gap'] or len(face['U'])!=4:
        return
    unselected=[(h,ds) for h,ds in highs if sorted(ds)==[1,1,4]]
    if len(unselected)!=4 or len({ds for h,ds in unselected})!=1:
        return
    strong=unselected[0][1].index(4)
    x=vertices[strong]
    a,b=[v for v in vertices if v!=x]
    low=f.disj(g for t,g in zip(choices,guards) if t[3]==strong)
    first=[]
    opposite=[]
    pair=[]
    ends=[low]
    for h,_ in unselected:
        p=fixed_ranks(matrices,h,a,x)
        q=fixed_ranks(matrices,h,b,x)
        ab=fixed_ranks(matrices,h,a,b)
        assert p is not None and q is not None and ab is not None
        ends.extend([f.disj((p[1],p[4])),f.disj((q[1],q[4]))])
        first.append(f.conj((p[1],q[1])))
        opposite.append(f.conj((p[4],q[4])))
        pair.append(ab)
    all_ends=f.conj(ends)
    both=f.conj((all_ends,f.disj(first),f.disj(opposite)))
    for p,q in combinations(pair,2):
        for t in range(1,5):
            f.clause(neg(all_ends),neg(p[t]),neg(q[t]))
    for p,a1,a4 in zip(pair,first,opposite):
        f.clause(neg(both),neg(a1),p[4])
        f.clause(neg(both),neg(a4),p[1])


def fill_private(f,pool,guards,cells,gap):
    zero=(0,0,0)
    profiles=[[tuple(map(int,c)) for c in row['cols']] for row in pool]
    width=max(map(len,profiles))
    for row in profiles:
        row.extend([zero]*(width-len(row)))
    previous=None
    for i in range(width):
        sizes=sorted({r[i] for r in profiles})
        flags=[f.disj(g for g,r in zip(guards,profiles) if r[i]==t) for t in sizes]
        bits=ordinary(f,sizes,flags,cells)
        if previous is not None:
            same=f.disj(g for g,r in zip(guards,profiles) if r[i]!=zero and r[i]==r[i-1])
            for j,b in enumerate(bits):
                f.clause(neg(same),neg(b),False if j==0 else previous[j-1])
        previous=cumulative(f,bits)
    for cell in cells:
        f.one(cell+[f.var()] if gap else cell)


def only_high(f,face,choices,guards,cells,boxes):
    presence=[]
    full=f.disj(g for t,g in zip(choices,guards) if t[4])
    for index,cell in enumerate(cells):
        for a,b in combinations(cell,2):
            f.clause(neg(a),neg(b))
        present=f.disj(cell)
        presence.append(present)
        if index in (0,21,42,63):
            f.clause(neg(full),neg(present))
    if face['gap']:
        return
    for j,box in enumerate(boxes):
        bits=[b for i,b in enumerate(presence) if box>>i&1]
        count=thresholds(f,bits)
        bounds=sorted({t[5][j] for t in choices})
        for lo,hi in bounds:
            guard=f.disj(g for t,g in zip(choices,guards) if t[5][j]==(lo,hi))
            if hi<lo:
                f.clause(neg(guard))
                continue
            if lo:
                f.clause(neg(guard),count[lo])
            if hi<len(bits):
                f.clause(neg(guard),neg(count[hi+1]))


def build(f,data,mode,prefix):
    matrices=high_data(f,data,prefix)
    costs=[[] for _ in range(data['k'])]
    expense=[]
    if mode=='cuts':
        bounds=json.loads((HERE/'k127-slice-bounds.json').read_text())
        boxes=[int(x,16) for x in bounds['regions']]
    for face,pool in zip(data['faces'],data['pools']):
        assert pool
        if mode=='cuts':
            choices=sorted({cut_type(r,face,bounds['bounds'],boxes) for r in pool})
        else:
            choices=[(r['cost'],r['z']) for r in pool]
        guards=list(f.domain(range(len(choices))).values())
        expense.append(collect(f,[r[1] for r in choices],guards))
        for i,v in enumerate(face['vertices']):
            costs[v].append(collect(f,[r[0][i] for r in choices],guards))
        cells=[[] for _ in range(64)]
        highs=[]
        for h,column in enumerate(data['columns']):
            dims=tuple(column[v] for v in face['vertices'])
            if not all(dims):
                continue
            highs.append((h,dims))
            mark(f,face,h,column,matrices,cells)
            if mode=='cuts':
                marks=[c[-1] for c in cells]
                lower=rank(dims)
                level=thresholds(f,marks,lower+face['gap']+1)
                f.clause(level[lower])
                f.clause(neg(level[lower+face['gap']+1]))
        if mode=='cuts':
            end_conditions(f,face,highs,matrices,choices,guards)
            only_high(f,face,choices,guards,cells,boxes)
        else:
            fill_private(f,pool,guards,cells,face['gap'])
    spare=data['spare']
    for v,row in enumerate(costs):
        fee=sums(f,row,3+4*spare,data['fees'][v])
        expense.append(collect(f,[a//4 for a in fee],fee.values()))
    sums(f,expense,spare)


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--cores',type=Path,required=True)
    cli.add_argument('--case',type=int,required=True)
    cli.add_argument('--mode',choices=('full','cuts'),required=True)
    cli.add_argument('--cnf',type=Path,required=True)
    cli.add_argument('--prefix',required=True)
    args=cli.parse_args()
    cmd=['node',str(HERE/'k127_price.mjs'),str(args.cores),'--profiles',str(args.case)]
    data=json.loads(subprocess.check_output(cmd))
    with tempfile.TemporaryFile('w+b') as tmp:
        f=Formula(tmp)
        build(f,data,args.mode,tuple(map(int,args.prefix.split('-'))))
        with args.cnf.open('wb') as out:
            out.write(f'p cnf {f.variables} {f.clauses}\n'.encode())
            tmp.seek(0)
            copyfileobj(tmp,out,1<<20)
    with args.cnf.open('rb') as stream:
        digest=file_digest(stream,'sha256').hexdigest()
    print(json.dumps(dict(case=args.case,mode=args.mode,rows=data['k'],variables=f.variables,
                          clauses=f.clauses,sha256=digest)))
