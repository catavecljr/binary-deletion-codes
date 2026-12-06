"""Reconstruct and verify the complete K4,4 four-support fan, including all ordinary faces."""
from collections import Counter,defaultdict
from itertools import combinations,product
from math import comb,prod
import json
from pathlib import Path
from earlier import lcs,square
from finite_field import lcs_lis,lcs_dp


def construct(write_words=False,shape=(4,4),return_rows=False,regular=False):
    a,b=shape
    assert (regular and a==b and a>=4) or (1<=a<=4 and 1<=b<=4)
    nverts=2+a+b
    side0=list(range(2,2+a));side1=list(range(2+a,nverts));strong=side0+side1
    pairs=list(product(side0,side1))
    color=(lambda p:(p[1]-(2+a)-(p[0]-2))%a) if regular else (lambda p:(p[0]-2+p[1]-(2+a))%4)
    shared={p for p in pairs if color(p)<4}
    missing=sorted(set(pairs)-shared)
    order_a=sorted(shared,key=lambda p:(color(p),p))+missing
    order_b=sorted(shared,key=lambda p:(color(p),-p[0],-p[1]))+missing
    all_labels={}
    def label(*key):
        if key not in all_labels:all_labels[key]=len(all_labels)
        return all_labels[key]
    def edge_symbol(weak,p,d):
        if d==(6 if weak==0 else 0) and p in shared:return label('high',p)
        return label('positive',weak,p,d)
    def low(v,ascending):
        ds=range(1,7) if ascending else range(6,0,-1)
        return [label('low',v,d) for d in ds for _ in range(4)]
    fan=[]
    for weak_order in (0,1):
        order=order_a if weak_order==0 else order_b
        front=side0 if weak_order==0 else list(reversed(side1))
        back=side1 if weak_order==0 else list(reversed(side0))
        before=[a for v in front for a in low(v,False)]
        after=[a for v in back for a in low(v,True)]
        cells=[edge_symbol(weak_order,p,3+i-j) for i,j in product(range(4),repeat=2) for p in order]
        fan.append(before+cells+after)
    for v in strong:
        left=v in side0
        sequence=[]
        def half(weak):
            order=order_a if weak==0 else order_b
            ds= [d for d in (range(7) if left else range(6,-1,-1)) if d!=(6 if weak==0 else 0)]
            return [edge_symbol(weak,p,d) for d in ds for p in reversed(order) if v in p for _ in range(4)]
        sequence.extend(half(0 if left else 1))
        middle=[]
        for p in reversed(order_a):
            if v not in p:continue
            if p in shared:
                middle.extend([label('high',p)]*4)
            else:
                for weak in ((0,1) if left else (1,0)):
                    middle.extend([edge_symbol(weak,p,6 if weak==0 else 0)]*4)
        for i,j in product(range(4),repeat=2):
            d=3+i-j
            sequence.extend([label('low',v,d)] if d else middle)
        sequence.extend(half(1 if left else 0));fan.append(sequence)
    assert list(map(len,fan))==[16*len(pairs)+24*len(strong)]*2+[56*sum(v in p for p in pairs)-4*sum(v in p for p in shared)+15 for v in strong]
    assert len(all_labels)==14*len(pairs)-len(shared)+6*len(strong)
    pair0=Counter(lcs_lis(a,b) for a,b in combinations(fan,2))
    assert max(pair0)<=4,[(i,j,lcs_lis(fan[i],fan[j])) for i,j in combinations(range(nverts),2) if lcs_lis(fan[i],fan[j])>4]
    active={tuple(sorted((w,x,y))) for w in (0,1) for x,y in pairs}|{(0,1,v) for v in strong}
    parts=[defaultdict(list) for _ in range(nverts)]
    for f in combinations(range(nverts),3):
        if f in active:continue
        for i,word in zip(f,square(0)):
            before=(i in side0) if i>=2 else (f[1] in side1)
            key=prod(i-j for j in f if i!=j)
            parts[i][before].append((key,f,[label('ordinary',f,a) for a in word]))
    rows=[]
    for v in range(nverts):
        get=lambda side:[a for _,_,word in sorted(parts[v][side]) for a in word]
        rows.append(get(True)+fan[v]+get(False))
    pair=Counter()
    for i,j in combinations(range(nverts),2):
        c=lcs_lis(rows[i],rows[j]);d=lcs(rows[i],rows[j]);assert c==d==lcs_dp(rows[i],rows[j]) and c<=4,(i,j,c,d)
        pair[c]+=1
    q=len(all_labels);C=comb(nverts,3);lengths=list(map(len,rows));L=8*q+16*C-sum(lengths)
    price=sum((-n)%4 for n in lengths)
    assert q==7*C-len(shared)-a-b and L==a+b and price==a+b
    if shape==(4,4):
        assert price>4*(q-7*C)+7*L and price==4*(q-7*C)+13*L
    assert all(set(Counter(w).values())<=set(range(1,5)) for w in rows)
    if write_words:
        assert shape==(4,4) and not regular
        target=Path(__file__).with_name('fan-words.json')
        target.write_bytes((json.dumps(dict(k=nverts,q=q,rows=rows),separators=(',',':'))+'\n').encode('ascii'))
    if return_rows:return rows
    return dict(q=q,k=nverts,s=q-7*C,L=L,lengths=lengths,fan_pair_lcs=dict(pair0),
                full_pair_lcs=dict(pair),quarter_price=price,claimed_quarter_bound=4*(q-7*C)+7*L)


if __name__=='__main__':print(json.dumps(construct(True)))
