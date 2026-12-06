"""Verify the two previously uncovered residue families and optional complete codes."""
import argparse
import gzip
from pathlib import Path
from collections import Counter
from itertools import combinations
import json
from math import comb, prod

from earlier import assign_shorts, outside_donors, square
from four_block import WORDS_25, lcs_lis


def build(k, full, word_dir=None):
    first = k % 60 == 30
    assert first or k % 60 == 41
    u = (k-(30 if first else 41))//60
    s, w, j = (19+38*u, 0, 6+13*u) if first else (26+38*u, 1, 8+13*u)
    groups, edges, capsules, forced, weak, slots, lows = [], [], [], {}, {}, [], set()
    delta, cursor = [0]*k, 0

    def group(size):
        nonlocal cursor
        part = tuple(range(cursor,cursor+size))
        cursor += size
        groups.append(part)
        return part

    def split(x,y,amount):
        edges.append((x,y,amount,len(groups)-1))
        delta[x] += amount
        delta[y] += 4-amount

    def path_or_star(vertices):
        if first:
            for z in vertices[1:]:
                split(vertices[0],z,3)
        else:
            for i in range(3):
                split(vertices[i],vertices[i+1],i+1)

    def capsule(part):
        capsules.append(part)
        for f,c in zip(combinations(part,3),(part[0],part[1],part[0],part[1])):
            forced[f] = c
        for i,change in zip(part,(-5,-5,-8,-8)):
            delta[i] += change
        split(part[0],part[1],2)

    for _ in range(u):
        p = group(8)
        capsule(p[:4])
        capsule(p[4:])
        path_or_star(p[2:4]+p[6:8])
    six = group(6)
    capsule(six[:4])
    path_or_star(six[2:6] if first else (six[4],six[2],six[3],six[5]))
    if w:
        p = group(3)
        weak[p] = p
        forced[p] = p[2]
        for i,change in zip(p,(-1,-3,3)):
            delta[i] += change
        split(p[0],p[2],2)
    for i in range(j):
        p = group(4)
        path_or_star(p)
        if first:
            lows.add(p[0])
            if i<4+7*u:
                lows.add(p[1])
    assert cursor == k and len(lows) == (k//3 if first else 0)
    for i,v in enumerate(delta):
        base = (-8 if i in lows else 4) if first else 0
        gap = 5-base-v
        assert gap % 4 == 0 and 0 <= gap <= 12
        slots.extend([i]*(gap//4))
    assert len(slots) == len(edges) == (22 if first else 29)+44*u
    donors = outside_donors(edges,groups,slots)
    assert Counter(donors) == Counter(slots)
    transfers = {}
    for (a,b,x,g),c in zip(edges,donors):
        f = tuple(sorted((a,b,c)))
        assert c not in groups[g] and f not in forced
        forced[f] = c
        transfers[f] = (a,b,c,x)
    shorts=Counter(forced.values())
    longs=Counter(i for f,c in forced.items() for i in f if i!=c)
    assert max(shorts.values()) <= 4 and max(longs.values()) <= 6
    d = comb(k-1,2)
    quotas = [(d+2)//3 if i in lows else d//3 for i in range(k)]
    descending = sorted(quotas)
    assert sum(quotas) == comb(k,3)
    for t in range(1,k):
        assert sum(descending[:t])-comb(t,3) >= min(4*t,6*(k-t))
    result = dict(k=k,s=s,octets=u,low_points=len(lows),splits=len(edges))
    if not full:
        return result

    chosen = assign_shorts(k,forced,quotas)
    parts, inside, offset = [[] for _ in range(k)], set(), 0
    for part in capsules:
        inside.update(combinations(part,3))
        for i, word in zip(part,WORDS_25):
            parts[i].append((0,part,[offset+int(c,36) for c in word]))
        offset += 25
    for f,c in chosen.items():
        if f in inside:
            continue
        if f in transfers:
            a,b,c,x=transfers[f]
        elif f in weak:
            a,b,c=weak[f]
            x=3
        else:
            a,b=(i for i in f if i!=c)
            x=0
        for i,piece in zip((a,b,c),square(x)):
            if f in weak:
                piece=[z-1 for z in piece if z]
            key=prod(i-j for j in f if j!=i)
            parts[i].append((key,f,[offset+z for z in piece]))
        offset += 7+bool(x)-(f in weak)
    rows = [[letter for _,_,piece in sorted(pp) for letter in piece] for pp in parts]
    n = 24*d+5
    assert offset == 7*comb(k,3)+s and all(len(row)==n for row in rows)
    assert all(max(Counter(row).values())<=4 for row in rows)
    pair = Counter(lcs_lis(a,b) for a,b in combinations(rows,2))
    assert max(pair) <= 4
    if word_dir is not None:
        word_dir.mkdir(parents=True,exist_ok=True)
        with gzip.open(word_dir/f'k-{k}.jsonl.gz','wt',encoding='ascii') as f:
            for row in rows:
                print(json.dumps(row,separators=(',',':')),file=f)
    result.update(q=offset,n=n,lcs_histogram=dict(pair))
    return result


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--full',type=int,nargs='*',default=[])
    cli.add_argument('--word-dir',type=Path)
    args=cli.parse_args()
    found=[]
    for k in range(5,6001):
        simple=(19*k+29)//30
        previous=(19*k+(-k%4)+29)//30
        if simple<previous:
            found.append(k)
            assert previous==simple+1
    assert found==[k for k in range(5,6001) if k%60 in (30,41)]
    sizes=sorted(set([30,41,90,101,150,161,210,221,270,281]+args.full))
    print(json.dumps(dict(residue_points=len(found),samples=[build(k,k in args.full,args.word_dir) for k in sizes])))


if __name__=='__main__':
    main()
