"""Check a fixed-triple search against exhaustive small words and search concrete quartet seeds."""
from collections import Counter
from itertools import combinations,product
import json
from pathlib import Path
import random
import subprocess
import sys

HERE=Path(__file__).resolve().parent
sys.path[:0]=[str(HERE.parent/'issue16-four-small'),str(HERE.parent/'issue16-small-triples'),str(HERE.parent/'issue16-three')]
from small_witnesses import witness
from q9_witness import WORDS as NINE
from witnesses import WORDS
from expand_witness import attach_edges
from four_orders import bit_lcs
from audit_hosted_middle import lcs

def run(exe,q,n,rows,limit):
    cmd=[str(exe.resolve()),str(q),str(n),str(limit),*rows]
    completed=subprocess.run(cmd,capture_output=True,text=True,check=True,timeout=90)
    answer=completed.stdout.split()
    assert len(answer) in (2,3)
    result=dict(command=cmd,exit=completed.returncode,stdout=completed.stdout,stderr=completed.stderr,
                status=answer[0],nodes=int(answer[1]))
    if answer[0]=='SAT':
        w=answer[2];assert len(w)==n and max(Counter(w).values())<=4 and all(0<=ord(c)-48<q for c in w)
        assert all(lcs(w,v)==bit_lcs(w,v)<=4 for v in rows)
        result['word']=w
    else:assert answer[0] in ('FIXED_TRIPLE_UNSAT','UNKNOWN') and len(answer)==2
    return result

def check(exe):
    rng=random.Random(5729)
    total=0
    for q,n in [(2,5),(2,6),(2,7),(3,5)]:
        words=[''.join(c) for c in product('012'[:q],repeat=n) if max(Counter(c).values())<=4]
        for _ in range(10):
            rows=rng.sample(words,3)
            expected=any(all(lcs(w,v)<=4 for v in rows) for w in words)
            actual=run(exe,q,n,rows,100000)
            assert actual['status']==('SAT' if expected else 'FIXED_TRIPLE_UNSAT')
            total+=1
    print(json.dumps(dict(independent_exhaustive_tests=total)))

def seed_triples(q,n):
    rng=random.Random(1600000+100*q+n)
    seen=set()
    def shorten(rows):
        if min(map(len,rows))<n:return
        for method in range(4):
            pick=[]
            for w in rows:
                indices=(list(range(n)) if method==0 else list(range(len(w)-n,len(w))) if method==1
                         else sorted(rng.sample(range(len(w)),n)))
                pick.append(''.join(chr(48+w[i]) for i in indices))
            key=tuple(sorted(pick))
            if key not in seen:
                seen.add(key);yield key
    # Restrict true quartet witnesses jointly to a smaller alphabet.
    for big in range(q,min(q+4,27)+1):
        rows=witness(big)
        for keep3 in combinations(rows,3):
            counts=[Counter(w) for w in keep3]
            for removed in combinations(range(big),big-q):
                if any(len(w)-sum(c[x] for x in removed)<n for w,c in zip(keep3,counts)):continue
                labels={c:i for i,c in enumerate([v for v in range(big) if v not in removed])}
                yield from shorten([[labels[c] for c in w if c in labels] for w in keep3])
    # Give each fresh letter to a pair of rows, in opposite block order, before
    # taking actual subsequences of an accepted triple.
    for base,rows in [(9,NINE),*sorted(WORDS.items(),reverse=True)]:
        if base>q:continue
        for a in range(q-base+1):
            for b in range(q-base-a+1):
                edges=['044']*a+['404']*b+['440']*(q-base-a-b)
                rng.shuffle(edges)
                yield from shorten(attach_edges([list(map(int,w)) for w in rows],edges,base))

def search(q,n,exe):
    kept=0
    with Path('evidence/fixed-triples.jsonl').open('w') as f:
        for i,words in enumerate(seed_triples(q,n)):
            assert all(lcs(a,b)==bit_lcs(a,b)<=4 for a,b in combinations(words,2))
            assert all(max(Counter(w).values())<=4 for w in words)
            r=run(exe,q,n,words,350000)
            print(json.dumps(r),file=f,flush=True);kept+=1
            if r['status']=='SAT':
                full=[*words,r['word']]
                result=dict(q=q,n=n,status='SAT',words=full,lcs=[lcs(a,b) for a,b in combinations(full,2)])
                print(json.dumps(result));return
            if i>=95:break
    print(json.dumps(dict(q=q,n=n,checked_fixed_triples=kept)))

if __name__=='__main__':
    exe=Path(sys.argv[1])
    if len(sys.argv)==2:check(exe)
    else:search(int(sys.argv[2]),int(sys.argv[3]),exe)
