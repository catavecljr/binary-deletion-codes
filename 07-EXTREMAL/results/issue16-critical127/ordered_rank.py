"""Common occurrence-rank matrices and high-letter order, as used in the five-loss joint run."""
from itertools import combinations, product
from odd_joint_cnf import neg
from projected_price import rank as min_rank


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


def high_data(f,data,prefix):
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
    for v in range(data["k"]):
        letters=[i for i,c in enumerate(cols) if c[v]]
        for h,j in combinations(letters,2):
            orders[v,h,j]=f.var()
        def before(a,b):
            return orders[v,a,b] if a<b else -orders[v,b,a]
        for h,j,m in combinations(letters,3):
            a,b,c=before(h,j),before(j,m),before(h,m)
            f.clause(-a,-b,c)
            f.clause(a,b,-c)
    for u,v in combinations(range(data["k"]),2):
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
    # The fifth-indexed row sees every high letter exactly once.  The orbit
    # restriction replaces the strong-row convention for identical columns.
    weak=5
    assert len(cols)==10 and len(set(prefix))==len(prefix) and all(c[weak]==1 for c in cols)
    assert set(prefix)<=set(range(len(cols)))
    for i,h in enumerate(prefix):
        for j in range(len(cols)):
            if j not in prefix[:i+1]:
                f.clause(orders[weak,h,j] if h<j else -orders[weak,j,h])
    # A four-letter chain fixes its four endpoint ranks, and five matches
    # cannot have the same order in both singleton rows.
    from itertools import permutations
    prefix_index={h:i for i,h in enumerate(prefix)}
    def orient(v,a,b):
        return orders[v,a,b] if a<b else -orders[v,b,a]
    for length in (4,5):
        for chain in permutations(range(10),length):
            indices=[prefix_index.get(h,len(prefix)) for h in chain]
            if indices!=sorted(indices):continue
            both=[]
            for a,b in zip(chain,chain[1:]):
                if a not in prefix_index:both.append(-orient(5,a,b))
                both.append(-orient(6,a,b))
            if length==5:f.clause(*both)
            else:
                for rank,h in enumerate(chain,1):
                    f.clause(*both,matrices[h,5,6][0,0].get(rank,False))
    return matrices,orders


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
