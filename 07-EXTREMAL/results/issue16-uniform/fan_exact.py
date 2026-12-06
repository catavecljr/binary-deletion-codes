"""Check line incidences, endpoint quotas, and the exact alphabet plateaus."""
from collections import Counter, deque
from fractions import Fraction
from itertools import combinations
from math import comb
from pathlib import Path
import json


def link(graph, a, b, capacity):
    graph[a].append([b, len(graph[b]), capacity])
    graph[b].append([a, len(graph[a])-1, 0])


def integral_roles(lines, points, weak_per_point):
    """Augment the integer weak-role flow on the actual line/vertex graph."""
    total_nodes=len(lines)+points+2
    source,total_sink=total_nodes-2,total_nodes-1
    graph=[[] for _ in range(total_nodes)]
    for i,line in enumerate(lines):
        link(graph,source,i,2)
        for v in line:link(graph,i,len(lines)+v,1)
    for v in range(points):link(graph,len(lines)+v,total_sink,weak_per_point)
    while True:
        level=[-1]*total_nodes;level[source]=0
        queue=deque([source])
        while queue:
            u=queue.popleft()
            for v,_,cap in graph[u]:
                if cap and level[v]<0:level[v]=1+level[u];queue.append(v)
        if level[total_sink]<0:break
        cursor=[0]*total_nodes
        def push(u,hope):
            if u==total_sink:return hope
            while cursor[u]<len(graph[u]):
                edge=graph[u][cursor[u]];v,rev,cap=edge
                if cap and level[v]==level[u]+1:
                    amount=push(v,min(hope,cap))
                    if amount:
                        edge[2]-=amount;graph[v][rev][2]+=amount
                        return amount
                cursor[u]+=1
            return 0
        while push(source,2):pass
    result=[sorted(v-len(lines) for v,_,cap in graph[i]
                   if len(lines)<=v<source and cap==0) for i in range(len(lines))]
    assert all(len(x)==2 for x in result)
    assert Counter(v for pair in result for v in pair)=={v:weak_per_point for v in range(points)}
    return result


def first_polynomial_configuration(lengths):
    r=5;k=comb(14,5);D=comb(k-1,2);b=100
    points={s:i for i,s in enumerate(combinations(range(14),5))}
    lines=[]
    for root in combinations(range(14),4):
        line=sorted(points[tuple(sorted((*root,z)))] for z in range(14) if z not in root)
        lines.append(line)
    weak=integral_roles(lines,k,1)
    local=[0]*k;incidence=Counter()
    for line,pair in zip(lines,weak):
        strong=sorted(set(line)-set(pair))
        for v,n in zip(pair+strong,lengths):local[v]+=n;incidence[v]+=1
    assert set(incidence.values())=={r}
    total_faces=comb(k,3);H=len(lines);free_degree=D-36*r
    target=24*D-b
    numerators=[28*free_degree+value-target for value in local]
    assert all(num%12==0 for num in numerators)
    quotas=[num//12 for num in numerators]
    assert sum(quotas)==total_faces-120*H
    assert all(0<=q<=free_degree and abs(3*q-free_degree)<60*r for q in quotas)
    q=7*total_faces-24*H
    assert k*b==200*H and 3*(8*q+16*total_faces-k*target)==7*total_faces-q
    assert k*(k-2)>12*44*r
    return dict(k=k,selected_lines=H,weak_per_point=1,strong_per_point=4,
                q=q,n=target,quota_range=[min(quotas),max(quotas)])


def pair_roles(degrees,axes):
    pool=[i for i,n in enumerate(degrees) for _ in range(n)]
    assert len(pool)==2*axes and max(degrees)<=axes
    paired=list(zip(pool[:axes],pool[axes:]))
    assert all(i!=j for i,j in paired)
    return paired


def top_up(vector,total):
    need=total-sum(vector)
    assert need>=0 and not need%4
    for j in range(need//4):vector[j%10]+=4
    return vector


def grid_roles(r,b):
    m,n=r//2,r-r//2
    assert min(m,n)>=15
    a=(r-b)%4;row=(10*a-2*n)%4;col=2*m%4
    A=[[0]*10 for _ in range(10)]
    for i in range(9):A[i][9]=row;A[9][i]=col
    A[9][9]=(col-9*row)%4
    B=[[(a-entry)%4 for entry in seq] for seq in A]
    for j in range(10):
        filled=top_up([seq[j] for seq in A],2*m)
        for i,val in enumerate(filled):A[i][j]=val
    for seq in B:top_up(seq,2*n)
    first=[pair_roles([seq[j] for seq in A],m) for j in range(10)]
    second=[pair_roles(seq,n) for seq in B]
    for i in range(10):
        for j in range(10):
            actual_weak=sum(i in edge for edge in first[j])+sum(j in edge for edge in second[i])
            assert actual_weak==A[i][j]+B[i][j] and (r-actual_weak-b)%4==0


def interval(R):
    k=60*10**R;D=comb(k-1,2)
    samples=[];pairs=set()
    for b in range(640,20*(R-3)+1):
        low=b//20-(b//20+b+1)%3;high=low+3
        d=b-20*low;lower=(60-d)*(k//60);upper=d*(k//60)
        assert 30<=low<high<=R and 0<=d<60
        assert lower%10**low==upper%10**high==0 and lower+upper==k
        assert (low+D+b)%3==(high+D+b)%3==0
        assert 20*(low*lower+high*upper)==k*b
        for rr in (low,high):
            key=rr,b%4
            if key not in pairs:grid_roles(rr,b);pairs.add(key)
        H=(low*lower+high*upper)//10
        assert 200*H==k*b and k*(k-2)>12*44*R
        end=3*k*b//25;start=3*k*(b-1)//25+1
        assert (25*start+3*k-1)//(3*k)==(25*end+3*k-1)//(3*k)==b
        if samples:assert samples[-1][2]+1==start
        samples.append((b,start,end))
    return dict(R=R,verified_plateaus=len(samples),role_matrices=len(pairs),
                min_b=samples[0][0],max_b=samples[-1][0],budgets=samples[-1][2]-samples[0][1]+1)


if __name__=='__main__':
    data=json.loads(Path(__file__).with_name('fan-words.json').read_bytes())
    sizes=list(map(len,data['rows']))
    assert [v%12 for v in sizes]==[4,4]+[7]*8 and max(abs(v-864) for v in sizes)==209
    for t in range(1,27*12,27):assert comb(5*t+9,9)%3==1
    print(json.dumps(dict(polynomial_configuration=first_polynomial_configuration(sizes),
                          intervals=[interval(r) for r in (35,40,75)])))
