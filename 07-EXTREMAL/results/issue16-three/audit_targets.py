"""Independent deficit-partition and degree-DP audit of the 84/34 target lists."""
import argparse
from collections import Counter
from functools import lru_cache
from itertools import combinations_with_replacement, permutations, product
import json
from pathlib import Path
import zipfile
import hashlib


ROWS=tuple(permutations(range(3)))


def canonical(columns):
    return min(" ".join(sorted("".join(c[i] for i in p) for c in columns)) for p in ROWS)


def obstructed(cols, patterns):
    # Try explicit injections rather than generating upward-closed pattern tables.
    for pat in patterns:
        targets=[sum(1<<j for j,b in enumerate(cols) if all(u<=v for u,v in zip(a,b))) for a in pat]
        if not all(targets):
            continue
        targets.sort(key=int.bit_count)
        def inject(i, used):
            if i==len(pat): return True
            hit=targets[i] & ~used
            while hit:
                bit=hit & -hit
                if inject(i+1,used|bit): return True
                hit^=bit
            return False
        if inject(0,0): return True
    return False


def deficits(m):
    found=set()
    # A column of deficit d contributes 4-d units of excess; d=0 is universal.
    for ds in combinations_with_replacement(range(4),m):
        if sum(ds)!=4*m-16 or ds.count(0)>1: continue
        ways=[]
        for d,num in sorted(Counter(ds).items()):
            opt=["444"] if d==0 else list({"4"*i+str(4-d)+"4"*(2-i) for i in range(3)})
            ways.append(combinations_with_replacement(sorted(opt),num))
        for assignment in product(*ways):
            cols=[c for group in assignment for c in group]
            found.add(canonical(cols))
    return found


@lru_cache(None)
def sufficient(lengths, edges):
    reachable={(0,0,0,0)}
    for missing in range(4):
        step={p[:missing]+(0,)+p[missing:] for p in permutations(lengths)}
        reachable={s for a in reachable for b in step if max(s:=tuple(x+y for x,y in zip(a,b)))<=74}
    return any(all(v%4==2 and 0<=74-v<=4*edges for v in row) and
               296-sum(row)==8*edges for row in reachable)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive",type=Path)
    parser.add_argument("profiles",type=Path)
    args=parser.parse_args()
    assert hashlib.sha256(args.archive.read_bytes()).hexdigest()=="bd546f7ea7932cb5edf7977c92a071882b0222fceb7e4d09d3dd26cb1a6283bc"
    with zipfile.ZipFile(args.archive) as z:
        src=[["444","444"]]+[l.split() for l in z.read("cores.txt").decode().splitlines()]
        for item in json.loads(z.read("profiles.stdout").splitlines()[0])["ternary_catalog"]:
            if item["witness"] is None:
                src.append(["".join(map(str,c)) for c in item["columns"]])
    patterns={tuple(sorted("".join(c[i] for i in p) for c in pat)) for pat in src for p in ROWS}
    necessary=set()
    priori=set()
    counts={}
    for m in range(4,8):
        ok=[s for s in deficits(m) if not obstructed(s.split(),patterns)]
        counts[m]=len(ok)
        for s in ok:
            lens=tuple(sorted(sum(map(int,row)) for row in zip(*s.split())))
            if m==7 and all(x%4==0 for x in lens): continue
            necessary.add(s)
            if sufficient(lens,29-4*m): priori.add(s)
    for filename,target in (("necessary84.txt",necessary),("sufficient34.txt",priori)):
        saved=(args.profiles/filename).read_text(encoding="ascii").splitlines()
        assert len(saved)==len(set(saved)) and set(saved)==target
    assert counts=={4:0,5:0,6:7,7:93} and len(necessary)==84 and len(priori)==34
    print(json.dumps(dict(surviving_orbits=counts,necessary=len(necessary),sufficient=len(priori))))


if __name__=="__main__":
    main()
