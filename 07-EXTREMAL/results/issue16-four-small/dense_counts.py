"""Necessary projected multiplicities for four near-full words, using earlier hosted obstructions."""

from functools import lru_cache
from itertools import combinations, combinations_with_replacement, permutations, product
import argparse
import json
from pathlib import Path
import sys
from charge_lp import rank
from shifted_layers import archived


@lru_cache(None)
def binary_domains(a,b):
    n=a+b
    all_masks=set()
    for ones in combinations(range(n),b):
        seq=['0']*n
        for i in ones:
            seq[i]='1'
        mask=0
        for five in combinations(range(n),5):
            v=0
            for i in five:
                v=2*v+int(seq[i])
            mask |= 1<<v
        all_masks.add(mask)
    minimal=[]
    for mask in sorted(all_masks,key=int.bit_count):
        if not any(other&mask==other for other in minimal):
            minimal.append(mask)
    return tuple(minimal)


@lru_cache(None)
def binary_ok(pairs):
    domains=sorted((binary_domains(*p) for p in pairs),key=len)
    def pick(i, occupied):
        if i==4:
            return True
        return any(not m&occupied and pick(i+1,occupied|m) for m in domains[i])
    return pick(0,0)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('src',type=Path)
    parser.add_argument('q',type=int)
    parser.add_argument('n',type=int)
    parser.add_argument('--output',type=Path)
    parser.add_argument('--stop-on-first',action='store_true')
    args = parser.parse_args()
    sys.path.insert(0,str(args.src.resolve()))
    from q9_search import canonical, embedding, profile
    q,n = args.q,args.n
    raw = archived(args.src/'evidence',q)
    known = sorted({canonical(profile(x)) for x in raw}, key=lambda p:(len(p),sum(map(sum,p)),p))
    core = []
    for p in known:
        if not any(embedding(k,p) for k in core):
            core.append(p)
    rows = [r for r in product(range(max(0,n-4*(q-1)),5),repeat=q) if sum(r)==n]

    @lru_cache(None)
    def allowed(cols):
        if sum(map(rank,cols))>64:
            return False
        for j,cap in enumerate((16,9,4,1)):
            if sum(max(0,sum(c)-8-j) for c in cols)>cap:
                return False
        return not any(embedding(k,cols) for k in core)

    def check(*rs):
        return allowed(canonical(tuple(zip(*rs))))

    output = set()
    for a in sorted({tuple(sorted(r)) for r in rows}):
        for i,b in enumerate(rows):
            for j in range(i,len(rows)):
                c=rows[j]
                if not check(a,b,c): continue
                for d in rows[j:]:
                    if check(a,b,d) and check(a,c,d) and check(b,c,d):
                        cols=tuple(zip(a,b,c,d))
                        key=min(' '.join(sorted(''.join(str(t[k]) for k in p) for t in cols))
                                for p in permutations(range(4)))
                        if not all(binary_ok(tuple(sorted(zip(u,v)))) for u,v in combinations(cols,2)):
                            continue
                        output.add(key)
                        if args.stop_on_first:
                            print(json.dumps({'q':q,'n':n,'status':'candidate','columns':key}))
                            return
    print(json.dumps({'q':q,'n':n,'candidate_orbits':len(output),'triple_orbits':allowed.cache_info().currsize,
                      'archive_minimum_patterns':len(core)}))
    if args.output:
        args.output.write_text(''.join(k+'\n' for k in sorted(output)),encoding='ascii')


if __name__=='__main__':
    main()
