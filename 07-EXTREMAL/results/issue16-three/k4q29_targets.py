"""Extract conditional tests for length 74 and lift any one-face sufficient witness."""
import argparse
from functools import lru_cache
from itertools import combinations, permutations, product
import json
from math import prod
from pathlib import Path
from k4q29_witness import lcs


@lru_cache(None)
def orientations(lengths,s):
    for choices in product(permutations(range(3)),repeat=4):
        base=[0]*4
        for d,perm in enumerate(choices):
            for i,k in zip((j for j in range(4) if j!=d),perm):
                base[i]+=lengths[k]
        diff=[74-b for b in base]
        if all(0<=v<=4*s and v%4==0 for v in diff) and sum(diff)==8*s:
            return choices,tuple(v//4 for v in diff)
    return None


def full_words(cols,raw):
    core=[[ord(x)-ord("0") for x in word] if isinstance(word,str) else list(word) for word in raw]
    if ["".join(str(w.count(i)) for w in core) for i in range(len(cols))]!=list(cols):
        raise ValueError("Core multiplicities")
    if any(lcs(x,y)>4 for x,y in combinations(core,2)):
        raise ValueError("Core LCS")
    sorted_rows=sorted(core,key=len)
    m=len(cols)
    choices,degrees=orientations(tuple(map(len,sorted_rows)),29-4*m)
    segments=[[] for _ in range(4)]
    for d,p in enumerate(choices):
        face=[i for i in range(4) if i!=d]
        for i,k in zip(face,p):
            key=prod(i-j for j in face if i!=j)
            segments[i].append((key,[d*m+c for c in sorted_rows[k]]))
    words=[[c for _,seg in sorted(r) for c in seg] for r in segments]
    deg=list(degrees)
    # Pair the two largest outstanding degrees; no degree can exceed half the sum.
    for edge in range(4*m,29):
        i,j=sorted(sorted(range(4),key=lambda k:-deg[k])[:2])
        assert deg[j]>0 and deg[i]>0
        deg[i]-=1
        deg[j]-=1
        # Prepending and appending in the same loop give opposite block orders.
        words[i][:0]=[edge]*4
        words[j].extend([edge]*4)
    assert deg==[0]*4
    pairs=[lcs(a,b) for a,b in combinations(words,2)]
    assert all(len(w)==74 and max(w.count(c) for c in range(29))<=4 for w in words)
    assert set.union(*map(set,words))==set(range(29)) and max(pairs)<=4
    return dict(words=words,lengths=list(map(len,words)),pair_lcs=pairs)


def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("profiles_dir",type=Path)
    cli.add_argument("--sat",type=Path)
    args=cli.parse_args()
    all_targets=[]
    priority=[]
    for m in (6,7):
        for line in (args.profiles_dir/f"m{m}.txt").read_text().splitlines():
            cols=line.split()
            lengths=tuple(sorted(sum(map(int,row)) for row in zip(*cols)))
            if m==7 and all(x%4==0 for x in lengths): continue
            all_targets.append(line)
            if orientations(lengths,29-4*m):
                priority.append(line)
    rest=sorted(set(all_targets)-set(priority))
    assert len(priority)==34 and len(rest)==50
    (args.profiles_dir/"sufficient34.txt").write_text("".join(x+"\n" for x in priority),encoding="ascii")
    (args.profiles_dir/"necessary84.txt").write_text("".join(x+"\n" for x in priority+rest),encoding="ascii")
    print(json.dumps(dict(single_core_sufficient=len(priority),at_least_one_necessary=len(all_targets))))
    if args.sat:
        for row in args.sat.read_text().splitlines():
            item=json.loads(row)
            if item.get("status")=="SAT" and item["profile"] in priority:
                print(json.dumps(full_words(item["profile"].split(),item["words"])))
                return
        raise SystemExit("No matching one-core sufficient SAT witness")


if __name__=="__main__":
    main()
