"""Build the exact left-hand diagonal strip and check all two/three-unit split roles."""
from collections import Counter
from itertools import combinations
from math import comb
import argparse,json

from earlier import assign_shorts
from overlap import assemble


def build(k,t,full=False,word_path=None):
    assert t>=1 and t<=(k//14 if k%3==0 else k//16)
    dc=comb(k-1,2)
    quartets=[]
    splits={}
    deleted=set()
    forced={}
    edges=[]
    roots=[]
    quotas=[]
    gain=[]
    offset=0
    nextroot=1

    def addvertices(n):
        nonlocal offset
        v=list(range(offset,offset+n));offset+=n
        gain.extend([0]*n);roots.extend([None]*n)
        return v

    def pairroots(x,y):
        nonlocal nextroot
        roots[x],roots[y]=nextroot,-nextroot
        nextroot+=1

    def quartet(p):
        quartets.append(tuple(p))
        for f,c in zip(combinations(p,3),(p[0],p[1],p[0],p[1])):
            face=tuple(sorted(f));assert face not in forced;forced[face]=c
        for i,u in zip(p,(-5,-5,-8,-8)):gain[i]+=u

    def split(a,b,c,x):
        face=tuple(sorted((a,b,c)));assert len(set(face))==3 and face not in forced
        forced[face]=c;splits[face]=(a,b,c,x)
        gain[a]+=x;gain[b]+=4-x;gain[c]+=4

    def corner(a,b,c):
        face=tuple(sorted((a,b,c)));assert face not in forced
        forced[face]=c;deleted.add(face);gain[a]-=4;gain[b]-=4;gain[c]-=1

    def edge(i,j):
        assert i!=j
        edges.append(tuple(sorted((i,j))));gain[i]+=4;gain[j]+=4

    if k%3:
        for _ in range(t):
            high=addvertices(8);low=addvertices(8)
            quotas.extend([dc//3-1]*8+[dc//3+1]*8)
            pairs=[high[z:z+2] for z in range(0,8,2)]
            for x,y in pairs:pairroots(x,y)
            for i,p in enumerate(pairs):quartet(p+pairs[(i+1)%4])
            for a,b,c,x in ((0,1,2,3),(1,2,3,2),(2,3,4,1),(4,5,6,3),(5,6,7,2),(6,7,0,1)):
                split(low[a],low[b],low[c],x)
            for i,j in ((0,4),(1,5),(1,5),(2,6),(3,7)):edge(low[i],low[j])
        addvertices(k-offset);quotas.extend([dc//3]*(k-len(quotas)))
    else:
        b,extra=divmod(k,6);extra//=3
        u,r=divmod(t,3)
        modules=[[7,3,0] for _ in range(u)]
        if r:
            m=3 if r==1 else 5
            if 7*u+m>b:
                assert (r,extra)==(1,1);m=2
                modules.append([m,r,1]);extra=0
            else:modules.append([m,r,0])
        left=b-sum(v[0] for v in modules)
        if not left and extra:
            modules[-1][2]=1;extra=0
        if left:modules.append([left,0,extra])
        for size,saving,ext in modules:
            high=addvertices(4*size);low=addvertices(2*size)
            quotas.extend([dc//3]*len(high)+[(dc+2)//3]*len(low))
            strong=[];weak=[]
            for i in range(size):
                p=high[4*i:4*i+4];weak.extend(p[:2]);strong.extend(p[2:]);
                pairroots(*p[:2]);pairroots(*p[2:]);quartet(p)
            special=None
            if ext:
                x,y,special=addvertices(3)
                quotas.extend([dc//3,dc//3,(dc+2)//3]);corner(x,y,special)
            if not saving:
                ends=sorted(strong+2*low+([special,special] if ext else []));h=len(ends)//2
                for x,y in zip(ends[:h],ends[h:]):edge(x,y)
                continue
            e=size-saving-ext
            n=3*size-saving+ext
            A=low+([special,special] if ext else [])+strong[:e]
            B=low[1:]+low[:1]+strong[e:len(strong)-2*saving]
            Z=[weak[0]]*(n-6*saving)+[w for w in strong[-2*saving:] for _ in range(3)]
            assert len(A)==len(B)==len(Z)==n and n-6*saving<=len(low)
            for a,b_,z in zip(A,B,Z):split(b_,z,a,3)
    assert len(quotas)==k and sum(quotas)==comb(k,3) and offset==k
    length=[28*dc-12*q+v for q,v in zip(quotas,gain)]
    n=24*dc-1
    assert min(length)==n and len(splits)+len(edges)-3*len(quartets)-len(deleted)==-t
    if not full:return dict(k=k,t=t,quartets=len(quartets),splits=len(splits),slack=sum(x-n for x in length))
    for i in range(k):
        if roots[i] is None:roots[i]=nextroot;nextroot+=1
    points=[(x,x**4) for x in roots]
    assert all(sum(roots[i] for i in q)==0 for q in quartets)
    chosen=assign_shorts(k,forced,quotas)
    return assemble(points,quartets,chosen,splits,deleted,edges,n,7*comb(k,3)-t,word_path)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--full',type=int,nargs='*',default=[15,16,17,18,21])
    args=parser.parse_args()
    count=0
    for k in range(14,301):
        for t in range(1,(k//14 if k%3==0 else k//16)+1):
            build(k,t);count+=1
    print(json.dumps(dict(arithmetic=count,actual=[build(k,k//(14 if k%3==0 else 16),True) for k in args.full])))
