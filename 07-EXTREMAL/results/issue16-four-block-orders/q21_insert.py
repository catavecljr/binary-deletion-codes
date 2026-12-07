"""Globally test placements of one new letter in the archived q=20, n=54 quartet."""
import argparse
from collections import Counter
from itertools import combinations,combinations_with_replacement
import json
from pathlib import Path
import sys

def positions(bits):
    while bits:
        bit=bits & -bits
        yield bit.bit_length()-1
        bits-=bit

def subword(row,gaps,fresh):
    result=[]
    count=Counter(gaps)
    for i,a in enumerate(row):
        result.extend([fresh]*count[i])
        result.append(a)
    result.extend([fresh]*count[len(row)])
    return result

def lcs_masks(row):
    masks={}
    for i,x in enumerate(row):
        masks[x]=masks.get(x,0)|(1<<i)
    return masks

def bit_lcs(left,masks):
    state=0
    for a in left:
        union=state | masks.get(a,0)
        state=union & ~(union-((state<<1)|1))
    return state.bit_count()

def table(left,right):
    dp=[[0]*(len(right)+1)]
    for a in left:
        row=[0]
        last=dp[-1]
        for i,b in enumerate(right):
            row.append(last[i]+1 if a==b else max(last[i+1],row[-1]))
        dp.append(row)
    return dp

def pair_allowed(left,right):
    before=table(left,right)
    after=table(left[::-1],right[::-1])
    assert before[-1][-1]<=4
    return [sum(1<<j for j in range(len(right)+1)
                if before[i][j]+after[len(left)-i][len(right)-j]<=3)
            for i in range(len(left)+1)]

def cliques(edges,first):
    for a in range(first):
        for b in positions(edges[0,1][a]):
            possible=edges[0,3][a] & edges[1,3][b]
            if possible:
                for c in positions(edges[0,2][a] & edges[1,2][b]):
                    for d in positions(possible & edges[2,3][c]):
                        yield a,b,c,d

def run(rows,full):
    assert len(rows)==4 and {len(r) for r in rows}=={54}
    fresh=20
    assert set().union(*map(set,rows))==set(range(fresh))
    pairs=list(combinations(range(4),2))
    single={p:pair_allowed(rows[p[0]],rows[p[1]]) for p in pairs}
    possible=[set() for _ in rows]
    counts=0
    for gaps in cliques(single,55):
        counts+=1
        for pool,g in zip(possible,gaps):
            pool.add(g)
    report=dict(seed=rows,one_insert_quartets=counts,participating_gaps=[sorted(p) for p in possible])
    if not counts:
        return dict(**report,two_insert_quartets=0)
    if not full:return report
    options=[list(combinations_with_replacement(sorted(p),2)) for p in possible]
    words=[[subword(w,g,fresh) for g in opts] for w,opts in zip(rows,options)]
    masks=[[lcs_masks(w) for w in line] for line in words]
    edges={}
    for i,j in pairs:
        adj=[]
        for index,(a,b) in enumerate(options[i]):
            allowed=single[i,j][a] & single[i,j][b]
            adj.append(sum(1<<h for h,(c,d) in enumerate(options[j])
                       if allowed>>c&1 and allowed>>d&1 and bit_lcs(words[i][index],masks[j][h])<=4))
        edges[i,j]=adj
    found=next(cliques(edges,len(options[0])),None)
    if found is None:return dict(**report,two_insert_quartets=0)
    result=[line[index] for line,index in zip(words,found)]
    return dict(**report,words=result,gaps=[line[index] for line,index in zip(options,found)],
                independent_lcs=[table(result[i],result[j])[-1][-1] for i,j in pairs])

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("seed_dir",type=Path)
    parser.add_argument("--full",action="store_true")
    args=parser.parse_args()
    sys.path.insert(0,str(args.seed_dir.resolve()))
    from small_witnesses import witness
    print(json.dumps(run(witness(20),args.full)))
