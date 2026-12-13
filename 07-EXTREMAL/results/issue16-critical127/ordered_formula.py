"""Encode the unique two-weak, three-strong joint rank skeleton at loss three."""
import argparse
from collections import Counter
from hashlib import sha256
from itertools import combinations,permutations,product
from pathlib import Path
import json,subprocess,tempfile


PAIRS=((0,1),(0,2),(1,2))
HIGHS=[(a,b,t) for a,b in combinations((2,3,4),2) for t in range(2)]
FACES=[(0,1,v) for v in (2,3,4)]+[(w,a,b) for w in (0,1) for a,b in combinations((2,3,4),2)]


def neg(v):return not v if type(v) is bool else -v


class Formula:
    def __init__(self,sink):self.sink=sink;self.variables=0;self.clauses=0
    def var(self):self.variables+=1;return self.variables
    def clause(self,*lits):
        if any(v is True for v in lits):return
        vals=tuple(dict.fromkeys(v for v in lits if v is not False))
        if any(-x in vals for x in vals):return
        self.clauses+=1
        if self.sink is not None:self.sink.write((' '.join(map(str,vals))+' 0\n').encode('ascii'))
    def one(self,xs):
        xs=tuple(xs);self.clause(*xs)
        for a,b in combinations(xs,2):self.clause(neg(a),neg(b))
    def disj(self,xs):
        xs=tuple(xs)
        if any(v is True for v in xs):return True
        xs=tuple(dict.fromkeys(v for v in xs if v is not False))
        if not xs:return False
        if len(xs)==1:return xs[0]
        out=self.var();self.clause(-out,*xs)
        for v in xs:self.clause(neg(v),out)
        return out
    def conj(self,xs):return neg(self.disj(neg(x) for x in xs))
    def domain(self,indices):
        indices=list(indices)
        if len(indices)==1:return {indices[0]:True}
        choices={i:self.var() for i in indices};self.one(choices.values());return choices


def read_options():
    path=Path(__file__).resolve().with_name('odd_loss_three.mjs')
    p=subprocess.run(['node',str(path),'--profiles'],check=True,capture_output=True)
    options=json.loads(p.stdout)
    for kind,pars in options.items():
        for case in pars:
            ds=list(map(lambda c:tuple(map(int,c)),case['cols']))
            expected=tuple(sum(d[i] for d in ds) for i in range(3))
            if kind=='positive':expected=tuple(x+y for x,y in zip(expected,(2,8,8)))
            assert tuple(case['rows'])==expected and case['quarters']==[(-v)%4 for v in expected]
            assert all(sorted(d)[1:]==[4,4] for d in ds)
            assert len(ds)+(2 if kind=='positive' else 0)==case['e']
            assert sum(case['quarters'])==4*(case['e']-7)+5*(kind=='low')
    return options


def high_orders(f,rank):
    vertices={v:[i for i,(a,b,_) in enumerate(HIGHS) if v<2 or v in (a,b)] for v in range(5)}
    order={}
    for v,letters in vertices.items():
        for a,b in combinations(letters,2):order[v,a,b]=f.var()
    def before(v,a,b):return order[v,a,b] if a<b else -order[v,b,a]
    for v,letters in vertices.items():
        for a,b,c in permutations(letters,3):f.clause(-before(v,a,b),-before(v,b,c),before(v,a,c))
    for u,v in combinations(range(5),2):
        shared=sorted(set(vertices[u])&set(vertices[v]))
        for a,b in permutations(shared,2):
            du,dv=before(u,a,b),before(v,a,b)
            if u>=2:
                # First/first matches of multiplicity-four symbols both have rank one.
                f.clause(-du,-dv);continue
            ra,rb=rank[a,u,v],rank[b,u,v]
            for x in range(1,5):
                for y in range(1,x+1):f.clause(-du,-dv,neg(ra[x]),neg(rb[y]))
    # Swap the two indistinguishable columns in each pair; permute the strong vertices.
    for i in (0,2,4):f.clause(before(0,i,i+1))
    f.clause(before(0,0,2));f.clause(before(0,2,4))


def marked(f,face,rank,cell_rows):
    active=[]
    for h,(a,b,_) in enumerate(HIGHS):
        if not all(v in (0,1,a,b) for v in face):continue
        active.append(h)
        if face[:2]==(0,1):
            domains=[rank[h,face[i],face[j]] for i,j in PAIRS]
            for x,y,z in product(range(1,5),repeat=3):
                bit=f.conj((domains[0][x],domains[1][y],domains[2][z]))
                cell_rows[(x-1)*16+(y-1)*4+z-1].append(bit)
        else:
            w,u,v=face;r,s=rank[h,w,u],rank[h,w,v]
            for x,y in product(range(1,5),repeat=2):
                bit=f.conj((r[x],s[y]))
                for z in range(4):cell_rows[(x-1)*16+(y-1)*4+z].append(bit)
    return active


def ordinary(f,sizes,marks,cell_rows):
    """Permit every monotone, diagonally strict rank array for the active counts."""
    act={(v,i):f.disj(k for d,k in zip(sizes,marks) if d[v]>i) for v in range(3) for i in range(4)}
    mats=[]
    for u,v in PAIRS:
        arr={}
        for i,j in product(range(4),repeat=2):
            relevant=[d for d in sizes if d[u]>i and d[v]>j]
            if not relevant:continue
            heights=range(1+min(i,j),1+max(4-min(d[u]-i-1,d[v]-j-1) for d in relevant))
            values=f.domain(heights);arr[i,j]=values
            for d,m in zip(sizes,marks):
                if d[u]>i and d[v]>j:
                    hi=4-min(d[u]-i-1,d[v]-j-1)
                    for h,lit in values.items():
                        if h>hi:f.clause(neg(m),neg(lit))
            for ii,jj,diag in ((i-1,j,0),(i,j-1,0),(i-1,j-1,1)):
                if (ii,jj) not in arr:continue
                for x,l in arr[ii,jj].items():
                    for y,m in values.items():
                        if y<x+diag:f.clause(neg(act[u,i]),neg(act[v,j]),neg(l),neg(m))
        mats.append(arr)
    bits=[f.var() for _ in range(64)]
    for i,j,k in product(range(4),repeat=3):
        if not any(d[0]>i and d[1]>j and d[2]>k for d in sizes):continue
        guard=(neg(act[0,i]),neg(act[1,j]),neg(act[2,k]))
        for (x,l),(y,m),(z,n) in product(mats[0][i,j].items(),mats[1][i,k].items(),mats[2][j,k].items()):
            f.clause(*guard,neg(l),neg(m),neg(n),bits[(x-1)*16+(y-1)*4+z-1])
    for j,b in enumerate(bits):cell_rows[j].append(b)
    return bits,(act[0,0],mats)


def cumulative(f,bits):
    vals=[];last=False
    for b in bits:last=f.disj((last,b));vals.append(last)
    return vals


def face_formula(f,face,entries,rank,seven,private,symmetry):
    selectors=list(f.domain(range(len(entries))).values())
    pieces=[[tuple(map(int,c)) for c in case['cols']] for case in entries]
    width=max(map(len,pieces));zero=(0,0,0)
    for row in pieces:row.extend([zero]*(width-len(row)))
    cells=[[] for _ in range(64)];high=marked(f,face,rank,cells)
    if face[:2]!=(0,1) and seven:
        is_seven=f.disj(s for c,s in zip(entries,selectors) if c['e']==7)
        w,u,v=face
        for h in high:
            for a,b in product(range(1,5),repeat=2):
                if (a,b) not in ((1,4),(4,1)):f.clause(neg(is_seven),neg(rank[h,w,u][a]),neg(rank[h,w,v][b]))
    if private:
        previous=None;prev_prefix=None
        for i in range(width):
            options=sorted({row[i] for row in pieces});flags=[f.disj(s for row,s in zip(pieces,selectors) if row[i]==v) for v in options]
            bits=ordinary(f,options,flags,cells)
            if symmetry and previous is not None:
                same=f.disj(s for row,s in zip(pieces,selectors) if row[i]!=zero and row[i]==row[i-1])
                for j,lit in enumerate(bits):f.clause(neg(same),neg(lit),False if not j else prev_prefix[j-1])
            previous=bits
            if symmetry:prev_prefix=cumulative(f,bits)
        for row in cells:f.one(row)
    else:
        for row in cells:
            for a,b in combinations(row,2):f.clause(neg(a),neg(b))
    return [{c:f.disj(s for row,s in zip(entries,selectors) if row['quarters'][j]==c) for c in range(4)} for j in range(3)]


def build(f,opts,faces,seven,private,symmetry):
    rank={}
    for i,(x,y,_) in enumerate(HIGHS):
        for u,v in ((0,1),(0,x),(0,y),(1,x),(1,y)):rank[i,u,v]=f.domain(range(1,5))
    high_orders(f,rank);charge=[[] for _ in range(5)]
    for face in faces:
        entries=opts['low' if face[:2]==(0,1) else 'positive']
        for v,row in zip(face,face_formula(f,face,entries,rank,seven,private,symmetry)):charge[v].append(row)
    for row in charge:
        old={0:True}
        for values in row:
            new=f.domain(range(4))
            for a,u in old.items():
                for b,v in values.items():f.clause(neg(u),neg(v),new.get(a+b,False))
            old=new


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cnf',type=Path)
    parser.add_argument('--count',action='store_true')
    parser.add_argument('--order-only',action='store_true')
    parser.add_argument('--without-seven',action='store_true')
    parser.add_argument('--without-private-symmetry',action='store_true')
    parser.add_argument('--face',type=int,choices=range(9))
    args=parser.parse_args();opts=read_options();faces=FACES if args.face is None else [FACES[args.face]]
    meta=dict(faces=faces,profiles={key:len(group) for key,group in opts.items()},
              seven=not args.without_seven,private=not args.order_only,private_symmetry=not args.without_private_symmetry)
    if args.cnf or args.count:
        with tempfile.TemporaryFile(mode='w+b') as temp:
            f=Formula(temp if args.cnf else None)
            build(f,opts,faces,meta['seven'],meta['private'],meta['private_symmetry'])
            meta.update(variables=f.variables,clauses=f.clauses)
            if args.cnf:
                h=sha256()
                with args.cnf.open('wb') as dest:
                    header=f'p cnf {f.variables} {f.clauses}\n'.encode('ascii');dest.write(header);h.update(header)
                    temp.seek(0)
                    while chunk:=temp.read(1<<20):dest.write(chunk);h.update(chunk)
                meta['cnf_sha256']=h.hexdigest()
    print(json.dumps(meta))
