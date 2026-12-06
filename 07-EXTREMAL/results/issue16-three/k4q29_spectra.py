"""Necessary multiplicity spectra at four-word equality (29,74).

Use only verified binary/ternary/4-column obstructions from the PR18 archive.
Global row labels are fixed; face sizes are sorted by the omitted row label.
"""
import argparse
from collections import Counter
from functools import lru_cache
import hashlib
from itertools import combinations, combinations_with_replacement, permutations, product
import json
from pathlib import Path
import zipfile


PERMS=list(permutations(range(3)))
TYPES=sorted({"".join(p) for n in "1234" for p in permutations("44"+n)})
EXCESS={v:sum(map(int,v))-8 for v in TYPES}
P18="bd546f7ea7932cb5edf7977c92a071882b0222fceb7e4d09d3dd26cb1a6283bc"


def oriented(cols):
    return {tuple(sorted("".join(c[i] for i in p) for c in cols)) for p in PERMS}


def forbidden(archive):
    assert hashlib.sha256(archive.read_bytes()).hexdigest()==P18
    with zipfile.ZipFile(archive) as z:
        assert z.read("plain.exit.txt").strip()==b"0" and z.read("audit.exit.txt").strip()==b"0"
        patterns=[("444","444")]
        for case in json.loads(z.read("profiles.stdout").splitlines()[0])["ternary_catalog"]:
            if case["witness"] is None:
                patterns.append(tuple("".join(map(str,c)) for c in case["columns"]))
        patterns.extend(tuple(line.split()) for line in z.read("cores.txt").decode().splitlines())
    bad=set()
    for pattern in patterns:
        for cols in oriented(pattern):
            opts=[[v for v in TYPES if all(a>=b for a,b in zip(v,c))] for c in cols]
            for lifted in product(*opts):
                bad.add(tuple(sorted(lifted)))
    return bad


def local(bad):
    shapes={i:[] for i in range(1,12)}
    def go(start,cols,excess):
        if excess==16:
            if cols==min(oriented(cols)):
                shapes[len(cols)].append(cols)
            return
        if len(cols)==11:
            return
        for j in range(start,len(TYPES)):
            c=TYPES[j]
            if excess+EXCESS[c]>16:
                continue
            if any(sub+(c,) in bad for n in (1,2,3) for sub in combinations(cols,n)):
                continue
            go(j,cols+(c,),excess+EXCESS[c])
    go(0,(),0)
    assert all(not shapes[i] for i in range(1,6))
    # Each of four faces has at least six columns, so at q=29 no face exceeds 11.
    return shapes


def pack(v):
    # All sums of four legal length vectors stay below 256 per coordinate.
    return sum(x<<(8*i) for i,x in enumerate(v))


def solve(shapes):
    oriented_lengths={}
    for m,sl in shapes.items():
        d=Counter()
        for s in sl:
            for cols in oriented(s):
                d[tuple(sum(map(int,row)) for row in zip(*cols))]+=1
        oriented_lengths[m]=d

    @lru_cache(None)
    def pair(i,mi,j,mj):
        def values(omit,m):
            return [(pack(v[:omit]+(0,)+v[omit:]),n) for v,n in oriented_lengths[m].items()]
        a=values(i,mi)
        b=values(j,mj)
        sums=Counter()
        for x,cx in a:
            for y,cy in b:
                sums[x+y]+=cx*cy
        return sums

    rows=[]
    for sizes in combinations_with_replacement(range(6,12),4):
        s=29-sum(sizes)
        if s<0:
            continue
        ab=pair(0,sizes[0],1,sizes[1])
        cd=pair(2,sizes[2],3,sizes[3])
        if len(ab)>len(cd):
            ab,cd=cd,ab
        total=0
        degrees=0
        for deg in product(range(s+1),repeat=4):
            if sum(deg)!=2*s:
                continue
            total_vector=pack(tuple(74-4*x for x in deg))
            count=sum(n*cd.get(total_vector-x,0) for x,n in ab.items())
            total+=count
            degrees+=bool(count)
        rows.append(dict(face_sizes=sizes,full_edges=s,admissible_degree_sequences=degrees,
                         oriented_core_spectra_with_degrees=total))
    return rows


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("pr18_zip",type=Path)
    p.add_argument("--out",type=Path)
    args=p.parse_args()
    shapes=local(forbidden(args.pr18_zip))
    print(json.dumps({"local_orbits":{k:len(v) for k,v in shapes.items()}}))
    if args.out:
        args.out.mkdir(parents=True,exist_ok=True)
        for m,v in shapes.items():
            if v:
                (args.out/f"m{m}.txt").write_text("".join(" ".join(c)+"\n" for c in v),encoding="ascii")
    for row in solve(shapes):
        print(json.dumps(row))


if __name__=="__main__":
    main()
