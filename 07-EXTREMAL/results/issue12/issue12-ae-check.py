"""Independent reconstruction: balanced assignment by capacitated matching; explicit LCS oracle."""
from collections import Counter, defaultdict
from itertools import combinations, permutations
from math import comb
import hashlib, json, sys
from pathlib import Path


def verify(words, q, n):
    from functools import lru_cache
    def lcs(x, y):
        @lru_cache(None)
        def visit(i, j):
            if i == len(x) or j == len(y): return 0
            if x[i] == y[j]: return 1 + visit(i+1, j+1)
            return max(visit(i+1,j),visit(i,j+1))
        return visit(0,0)
    assert all(len(w)==n and min(w)>=0 and max(w)<q and max(Counter(w).values())<=2 for w in words)
    pairs = [lcs(x,y) for x,y in combinations(words,2)]
    assert max(pairs)<=2 and n>2
    return pairs


def make(k,q):
    tri=list(combinations(range(k),3)); C=len(tri); n=(4*q+4*C)//k
    # Match each triangle to one vertex slot. Each vertex gets floor(C/k) or ceil(C/k).
    slots=[i for i in range(k) for _ in range(C//k+(i<C%k))]; held={}
    def assign(t,seen):
        for j,i in enumerate(slots):
            if i not in t or j in seen: continue
            seen.add(j)
            if j not in held or assign(held[j],seen): held[j]=t; return True
        return False
    for t in tri: assert assign(t,set())
    short={t:slots[j] for j,t in held.items()}; switch={}
    if n%2:
        pair=list(zip(range(0,k-1,2),range(1,k,2)))
        for idx,(u,v) in enumerate(pair):
            w=pair[(idx+1)%len(pair)][1]; switch[tuple(sorted((u,v,w)))]=(w,u,v)
    chunks=[[] for _ in range(k)]; e=0
    for t in tri:
        if t in switch: order=switch[t]; seed=('002311','1120332','3221300'); size=4
        else: order=(short[t],*(x for x in t if x!=short[t])); seed=('0120','110022','220011'); size=3
        for i,w in zip(order,seed):
            j,l=[v for v in t if v!=i]; chunks[i].append(((i-j)*(i-l),t,[e+int(a) for a in w]))
        e+=size
    words=[[a for _,_,chunk in sorted(col) for a in chunk] for col in chunks]; core=list(map(len,words))
    r=q-e; deg=[(n-len(w)+1)//2 for w in words]; assert 0<=min(deg)<=max(deg)<=r and sum(deg)<=2*r
    goal=deg.copy()
    while sum(deg)<2*r: deg[min(range(k),key=deg.__getitem__)]+=1
    edges=defaultdict(list)
    for a in range(e,q):
        u,v=sorted(range(k),key=deg.__getitem__,reverse=True)[:2]; assert deg[v]>0
        deg[u]-=1; deg[v]-=1; edges[tuple(sorted((u,v)))].append(a)
    assert not any(deg)
    for (u,v),ids in edges.items():
        words[u][:0]=[a for a in ids for _ in range(2)]; words[v].extend(a for a in reversed(ids) for _ in range(2))
    words=[w[:n] for w in words]; pairs=verify(words,q,n)
    return dict(k=k,q=q,n=n,core_lengths=core,required_degrees=goal,lcs=pairs,words=words)


if __name__=='__main__':
    print(sys.version)
    p=(1,1,2,4)
    for h in range(4,8):
        def grid(c): return sum(comb(c,t)*comb(h-c,3-t)*p[t] for t in range(4))
        print('h',h,'2B margins',[grid(c)-2*(h+c-4) for c in range(h+1)],'2J margins',[2+grid(c)+2*comb(c,3)-4*(h+c-4) for c in range(h+1)])
    for k,q in ((4,21),(5,42),(6,72)):
        cert=make(k,q); text=json.dumps(cert,sort_keys=True,separators=(',',':'))
        if len(sys.argv)>1: (Path(sys.argv[1])/f'k{k}-q{q}.json').write_text(text+'\n',encoding='utf-8')
        print({key:value for key,value in cert.items() if key!='words'},'sha256(canonical JSON)',hashlib.sha256(text.encode()).hexdigest())
