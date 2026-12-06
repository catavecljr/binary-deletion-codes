"""Check the four high-only obstructions and retain actual high words for the other five."""

from argparse import ArgumentParser
from itertools import combinations,product
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent),str(HERE.parents[1]/'issue16')]
from endpoint_profiles import pair_domains,reconstruct
from support3_middle import lcs


def multiset_words(counts,prefix=''):
    if not any(counts):
        yield prefix
    for i,n in enumerate(counts):
        if n:
            counts[i]-=1
            yield from multiset_words(counts,prefix+str(i))
            counts[i]+=1


def check(cols,words):
    assert len(words)==4 and all(len(w)==sum(c[i] for c in cols) for i,w in enumerate(words))
    assert all(w.count(str(j))==c[i] for i,w in enumerate(words) for j,c in enumerate(cols))
    assert all(lcs(x,y)<=4 for x,y in combinations(words,2))


def classify(cols,index):
    # This positive example avoids enumerating nearly fifty million binary trace triples.
    if index==2:
        words=['00220122111','12102102','2001120','111122220000']
        check(cols,words)
        return dict(index=index,high=cols,status='SAT',exhausted=False,models=[words])
    short=min(range(4),key=lambda i:sum(c[i] for c in cols))
    triple=[tuple(c[i] for i in range(4) if i!=short) for c in cols]
    domains=[pair_domains(x,y) for x,y in combinations(triple,2)]
    shortwords=tuple(multiset_words([c[short] for c in cols]))
    trios=set()
    for edges in product(*domains):
        current=[]
        for projected in zip(*edges):
            w=reconstruct(*projected)
            if w is None or any(lcs(w,t)>4 for t in current):
                break
            current.append(w)
        if len(current)==3:
            trios.add(tuple(current))
    models=set()
    for current in trios:
        for w in shortwords:
            if all(lcs(w,t)<=4 for t in current):
                four=current[:short]+(w,)+current[short:]
                check(cols,four)
                models.add(four)
    return dict(index=index,high=cols,status='SAT' if models else 'UNSAT',short_row=short,exhausted=True,
                binary_domains=list(map(len,domains)),long_triples=len(trios),models=sorted(models))


if __name__=='__main__':
    p=ArgumentParser(description=__doc__)
    p.add_argument('tables',type=Path)
    p.add_argument('proofs',type=Path)
    p.add_argument('open',type=Path)
    a=p.parse_args()
    tables=a.tables.read_text().splitlines()
    assert len(tables)==9
    result=[]
    for i,t in enumerate(tables):
        high=[tuple(map(int,c)) for c in t.split() if '0' not in c]
        assert len(high)==3
        result.append(classify(high,i))
    remaining=[r['index'] for r in result if r['status']=='SAT']
    assert remaining==[2,5,6,7,8]
    assert [len(r['models']) for r in result]==[0,0,1,0,0,144,144,576,144]
    assert [r['long_triples'] for r in result if r['status']=='UNSAT']==[8,32,8,32]
    a.proofs.write_text(json.dumps(result,indent=2)+'\n',encoding='ascii')
    a.open.write_text(''.join(tables[i]+'\n' for i in remaining),encoding='ascii')
    print(json.dumps(dict(excluded=[0,1,3,4],remaining=remaining)))
