"""Nine linked rank cubes and one ordinary cube for each surviving k=73 skeleton."""
import argparse
from hashlib import sha256
from itertools import combinations,permutations,product
from pathlib import Path
import json
import subprocess
import tempfile

from odd_joint_cnf import Formula,neg,ordinary,cumulative
from projected_price import rank as min_rank


def profile_data(index):
    source=Path(__file__).with_name('k73_screen.mjs')
    raw=subprocess.run(['node',str(source),'--profiles',str(index)],capture_output=True,check=True)
    data=json.loads(raw.stdout)
    assert data['k']==5 and len(data['faces'])==len(data['pools'])==10
    return data


def fixed_matrix(f,a,b,constant):
    if constant:
        assert min(a,b)==1
        one=f.domain(range(1,5))
        return {(i,j):one for i,j in product(range(a),range(b))}
    matrix={}
    for i,j in product(range(a),range(b)):
        d=f.domain(range(1+min(i,j),5-min(a-i-1,b-j-1)))
        matrix[i,j]=d
        for di,dj in ((1,0),(0,1),(1,1)):
            for u,x in matrix.get((i-di,j-dj),{}).items():
                for v,y in d.items():
                    if v<u+int(di==dj):
                        f.clause(neg(x),neg(y))
    return matrix


def high_data(f,data):
    cols=data['columns']
    fixed=set()
    for face in data['faces']:
        if face['gap']:
            continue
        vertices=tuple(face['vertices'])
        for h,col in enumerate(cols):
            if sorted(col[v] for v in vertices)!=[1,1,4]:
                continue
            for u,v in combinations(vertices,2):
                fixed.add((h,u,v))
    matrices={}
    for h,col in enumerate(cols):
        for u,v in combinations([v for v,x in enumerate(col) if x],2):
            matrices[h,u,v]=fixed_matrix(f,col[u],col[v],(h,u,v) in fixed)
    orders={}
    for v in range(5):
        letters=[i for i,c in enumerate(cols) if c[v]]
        for h,j in combinations(letters,2):
            orders[v,h,j]=f.var()
        def before(a,b):
            return orders[v,a,b] if a<b else -orders[v,b,a]
        for h,j,m in combinations(letters,3):
            a,b,c=before(h,j),before(j,m),before(h,m)
            f.clause(-a,-b,c)
            f.clause(a,b,-c)
    for u,v in combinations(range(5),2):
        letters=[j for j,c in enumerate(cols) if c[u] and c[v]]
        for a,b in combinations(letters,2):
            A=matrices[a,u,v][0,0]
            B=matrices[b,u,v][0,0]
            x,y=orders[u,a,b],orders[v,a,b]
            for r,h in A.items():
                for s,j in B.items():
                    if r>=s:
                        f.clause(-x,-y,neg(h),neg(j))
                    if s>=r:
                        f.clause(x,y,neg(h),neg(j))
    # Identical support and frequency columns are private names within their orbit.
    for a,b in combinations(range(len(cols)),2):
        if cols[a]==cols[b]:
            f.clause(orders[0,a,b])
    return matrices


def at_most(f,bits,maximum):
    old=[True]+[False]*(maximum+1)
    for i,b in enumerate(bits):
        new=[True]
        for t in range(1,maximum+2):
            if t>i+1:
                new.append(False)
            else:
                new.append(f.disj((old[t],f.conj((b,old[t-1])))))
        old=new
    f.clause(neg(old[-1]))


def mark(f,face,h,col,matrices,cells):
    vertices=tuple(face['vertices'])
    if any(not col[v] for v in vertices):
        return
    a,b,c=vertices
    dims=tuple(col[v] for v in vertices)
    pairs=[matrices[h,u,v] for u,v in combinations(vertices,2)]
    # A fully constant pair of weak/strong ranks on both sides of a 144
    # gives the exact four-cell line and needs no per-occurrence selectors.
    if dims==(1,4,4) and len({id(d) for d in pairs[0].values()})==len({id(d) for d in pairs[1].values()})==1:
        for x,X in pairs[0][0,0].items():
            for y,Y in pairs[1][0,0].items():
                bit=f.conj((X,Y))
                for z in range(4):
                    cells[16*(x-1)+4*(y-1)+z].append(bit)
        return
    bits=[f.var() for _ in range(64)]
    for i,j,k in product(*(range(d) for d in dims)):
        for (x,X),(y,Y),(z,Z) in product(pairs[0][i,j].items(),pairs[1][i,k].items(),pairs[2][j,k].items()):
            f.clause(neg(X),neg(Y),neg(Z),bits[16*(x-1)+4*(y-1)+z-1])
    if min_rank(dims)<=2:
        at_most(f,bits,min_rank(dims)+face['gap'])
    for target,bit in zip(cells,bits):
        target.append(bit)


def sums(f,groups,cap,initial=0):
    old={initial:True}
    for domain in groups:
        new=f.domain(range(cap+1))
        for a,X in old.items():
            for b,Y in domain.items():
                f.clause(neg(X),neg(Y),new.get(a+b,False))
        old=new
    return old


def collect(f,values,selectors):
    return {a:f.disj(l for b,l in zip(values,selectors) if b==a) for a in sorted(set(values))}


def build(f,data):
    cols=data['columns']
    matrices=high_data(f,data)
    costs=[[] for _ in range(5)]
    extras=[]
    face_slacks=[]
    budget=65-len(cols)
    for face,pool in zip(data['faces'],data['pools']):
        assert pool
        sels=list(f.domain(range(len(pool))).values())
        widths=[r['pc'] for r in pool]
        minimum=min(widths)
        budget-=minimum
        extras.append(collect(f,[x-minimum for x in widths],sels))
        face_slacks.append(collect(f,[r['z'] for r in pool],sels))
        for j,v in enumerate(face['vertices']):
            costs[v].append(collect(f,[r['cost'][j] for r in pool],sels))
        pieces=[[tuple(map(int,c)) for c in entry['cols']] for entry in pool]
        assert [len(p) for p in pieces]==widths
        zero=(0,0,0)
        for p in pieces:
            p.extend([zero]*(max(widths)-len(p)))
        cells=[[] for _ in range(64)]
        for h,col in enumerate(cols):
            mark(f,face,h,col,matrices,cells)
        previous=None
        for i in range(max(widths)):
            sizes=sorted({p[i] for p in pieces})
            flags=[f.disj(s for p,s in zip(pieces,sels) if p[i]==t) for t in sizes]
            bits=ordinary(f,sizes,flags,cells)
            if previous is not None:
                same=f.disj(s for p,s in zip(pieces,sels) if p[i]!=zero and p[i]==p[i-1])
                for j,lit in enumerate(bits):
                    f.clause(neg(same),neg(lit),False if j==0 else previous[j-1])
            previous=cumulative(f,bits)
        for occ in cells:
            if face['gap']:
                occ.append(f.var())
            f.one(occ)
    qs=sums(f,extras,budget)
    residual=[]
    for v in range(5):
        fee=sums(f,costs[v],3+4*data['spare'],data['fees'][v])
        face_slacks.append(collect(f,[int(a>=4) for a in fee],fee.values()))
        residual.append(collect(f,[(-1-a)%4 for a in fee],fee.values()))
    sums(f,face_slacks,data['spare'])
    rem=sums(f,residual,4*budget)
    for q,X in qs.items():
        for r,Y in rem.items():
            if 4*q+r>4*budget:
                f.clause(neg(X),neg(Y))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--case',type=int,choices=(27,28,31,33),required=True)
    p.add_argument('--cnf',type=Path)
    a=p.parse_args()
    data=profile_data(a.case)
    with tempfile.TemporaryFile('w+b') as tmp:
        f=Formula(tmp if a.cnf else None)
        build(f,data)
        result=dict(case=a.case,variables=f.variables,clauses=f.clauses,
                    rank_gap=data['rank_gap'],spare=data['spare'])
        if a.cnf:
            header=f'p cnf {f.variables} {f.clauses}\n'.encode('ascii')
            digest=sha256(header)
            with a.cnf.open('wb') as out:
                out.write(header)
                digest.update(header)
                tmp.seek(0)
                while chunk:=tmp.read(1<<20):
                    out.write(chunk)
                    digest.update(chunk)
            result['sha256']=digest.hexdigest()
    print(json.dumps(result))
