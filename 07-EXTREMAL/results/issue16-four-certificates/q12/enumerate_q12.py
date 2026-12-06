"""Check the two-/three-universal-letter branches at q=12, n=35."""

import argparse
from collections import Counter
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, permutations, product
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
RESULTS = HERE.parents[1]
for folder in (HERE.parent, RESULTS/'issue16-four-small', RESULTS/'issue16-three'):
    sys.path.insert(0,str(folder))
from dense_counts import binary_ok
from face_odd_cases import layers, rows
from q16_reduction import rank
from q9_search import canonical, embedding, fmt, profile
from support3_middle import B

IND = tuple(range(4))
PERMS = tuple(permutations(IND))
TRIPLE_ENDPOINTS = (0,4,7,11,14,16,20,22,26,29,31)
NEAR_FORBIDDEN = {(4,(13,14,16)), (4,(14,14,15)), (5,(17,17,19))}
NEW_FORBIDDEN = {(4,(13,15,15)), (5,(15,19,19))}


@lru_cache(None)
def admissible_lengths(f, ordered):
    if ordered[0] < f or ordered[2] > 4*f or sum(ordered) > 8*f+B(f):
        return False
    # The largest face considered here has three private and three universal letters.
    assert 0 <= f <= 6
    if sum(ordered) == 8*f+B(f) and ordered != (B(f),4*f,4*f):
        return False
    loss = 16 + 8*f - sum(ordered)
    if sum((4*f-v)//4 for v in ordered) < 3-loss or (f,ordered) in NEAR_FORBIDDEN:
        return False
    for e in range(len(TRIPLE_ENDPOINTS)-f):
        goal = TRIPLE_ENDPOINTS[f+e] + 1 - int(f+e == 9 and e > 0)
        degrees = [max(0,(goal-v+3)//4) for v in ordered]
        if max(degrees) <= e and sum(degrees) <= 2*e:
            return False
    return True


@lru_cache(None)
def face_cap(f, parts):
    gains = [sum(c)-8 for c in parts]
    cap = B(f)
    for t in range(1,len(parts)+1):
        for subset in combinations(gains,t):
            cap = min(cap,B(f+t)-sum(subset))
    for j in range(5):
        cap = min(cap,j*f+(4-j)**2-sum(max(0,s-j) for s in gains))
    cap = min(cap,(64-sum(map(rank,parts)))//4)
    avail11 = max(0,3-sum(s>=3 for s in gains))
    avail12 = max(0,1-sum(s>=4 for s in gains))
    return min(cap,2*f+min(f,avail11)+min(f,avail12))


def projections(high):
    return [tuple(tuple(c[i] for i in IND if i != d) for c in high) for d in IND]


@lru_cache(None)
def local_lengths(f, parts, total, new_cuts):
    out = []
    for x in range(f,4*f+1):
        for y in range(f,4*f+1):
            w = x,y,total-x-y
            if not f <= w[2] <= 4*f:
                continue
            allowed = True
            for n in range(len(parts)+1):
                for subset in combinations(parts,n):
                    lens = tuple(sorted(v+sum(c[i] for c in subset) for i,v in enumerate(w)))
                    if not admissible_lengths(f+n,lens) or new_cuts and (f+n,lens) in NEW_FORBIDDEN:
                        allowed = False
                        break
                if not allowed:
                    break
            if allowed:
                out.append(w)
    return tuple(out)


def two_sizes(stats):
    for row in combinations_with_replacement(tuple(product(range(1,5),repeat=2)),4):
        if row > tuple(sorted((y,x) for x,y in row)):
            continue
        stats['two_letter_orbits'] += 1
        if not binary_ok(row):
            continue
        stats['binary_ok'] += 1
        high = tuple(zip(*row))
        parts = projections(high)
        maxface = [10-(35-sum(r)+3)//4 for r in row]
        order = [p for p in PERMS if tuple(row[i] for i in p) == row or
                 tuple(row[i][::-1] for i in p) == row]
        for fs in product(*(range(i+1) for i in maxface)):
            if sum(fs)>10 or any(tuple(fs[i] for i in p)<fs for p in order):
                continue
            room = 80+sum(map(sum,high))+sum(face_cap(f,p) for f,p in zip(fs,parts))-140
            if room>=0:
                stats['cap_shapes'] += 1
                yield high,fs,room


def read_sizes(path):
    for line in path.read_text().splitlines():
        s = line.split()
        assert len(s)==8
        yield tuple(tuple(map(int,c)) for c in s[:3]),tuple(map(int,s[3:7])),int(s[7])


def encode_size(high,fs,room):
    return ' '.join([''.join(map(str,c)) for c in high]+list(map(str,fs))+[str(room)])


def audit(args):
    negatives = [(profile(s),s) for s in sorted(args.cores.read_text().splitlines(),key=lambda x:(len(x),x))]
    assert len(negatives)==185
    used = set()

    @lru_cache(None)
    def possible(cols):
        if not layers(cols):
            return False
        for core,label in negatives:
            if len(core)>len(cols):
                break
            if embedding(core,cols):
                used.add(label)
                return False
        return True

    @lru_cache(None)
    def spectra(f,parts,length):
        possibilities = {tuple(sorted(zip(*r))) for r in product(*(rows(f,x) for x in length))}
        return tuple(s for s in sorted(possibilities) if possible(canonical(tuple(sorted(parts+s)))))

    full = args.stage == 'spectra'
    two = args.stage == 'two'
    stats = Counter()
    inputs = two_sizes(stats) if two else read_sizes(args.sizes)
    output, mapping = [], []
    for high,fs,room in inputs:
        parts = projections(high)
        e = 12-len(high)-sum(fs)
        caps = [face_cap(f,p) for f,p in zip(fs,parts)]
        assert e>=0 and 8*(12-len(high))+sum(map(sum,high))+sum(caps)-140 == room
        if not two:
            stats['read'] += 1
            if any(not binary_ok(tuple(sorted(zip(c,t)))) for c,t in combinations(high,2)):
                continue
            stats['binary'] += 1
            if any(not possible(canonical(p)) for p in parts):
                continue
            stats['high_faces'] += 1
        domains = []
        for d,(f,p,cap) in enumerate(zip(fs,parts,caps)):
            group = []
            for z in range(room+1):
                for w in local_lengths(f,p,8*f+cap-z,full):
                    shifted = w[:d]+(0,)+w[d:]
                    for spec in spectra(f,p,w) if full else [()]:
                        group.append((z,shifted,tuple(c[:d]+(0,)+c[d:] for c in spec)))
            domains.append(group)
        if not all(domains):
            continue
        stats['local_shapes' if two else 'local'] += 1
        order = sorted(IND,key=lambda d:len(domains[d]))
        tables = set()

        def visit(k,accum,cols,cost):
            if k == 4:
                degree = [(35-v+3)//4 for v in accum]
                if max(degree)>e or sum(degree)>2*e:
                    return False
                if full:
                    assert e==0 and accum==(35,35,35,35)
                    canon = min(tuple(sorted(tuple(c[i] for i in perm) for c in cols)) for perm in PERMS)
                    tables.add(fmt(canon))
                return True
            found = False
            d = order[k]
            for loss,w,more in domains[d]:
                if cost+loss>room:
                    continue
                nxt = tuple(v+x for v,x in zip(accum,w))
                if any(v>35 or v+4*(e+sum(fs[t] for t in order[k+1:] if t!=i))<35 for i,v in enumerate(nxt)):
                    continue
                if visit(k+1,nxt,cols+more,cost+loss):
                    found=True
                    if not full:
                        return True
            return found

        if visit(0,tuple(map(sum,zip(*high))),high,0):
            line = encode_size(high,fs,room)
            output.append(line)
            if full:
                mapping.append(dict(size=line,tables=sorted(tables)))
    if two:
        assert stats == {'two_letter_orbits':1996,'binary_ok':1970,'cap_shapes':38,'local_shapes':3} and not output
    elif full:
        assert stats == {'read':15,'binary':15,'high_faces':15,'local':15} and len(output)==7
        tables=sorted({s for r in mapping for s in r['tables']})
        assert sorted(len(r['tables']) for r in mapping)==[1,1,1,1,1,2,2]
        assert tables==(HERE.parent/'q12n35-three-high-tables.txt').read_text().splitlines() and len(tables)==9
        args.tables.write_text(''.join(s+'\n' for s in tables),encoding='ascii')
    else:
        assert stats=={'read':3800,'binary':3479,'high_faces':3328,'local':1095} and len(output)==15
    args.out.write_text(''.join(s+'\n' for s in output),encoding='ascii')
    report=dict(stage=args.stage,counts=stats,kept=len(output),used_cores=sorted(used),table_groups=mapping)
    args.report.write_text(json.dumps(report,indent=2)+'\n',encoding='ascii')
    print(json.dumps(dict(stage=args.stage,counts=stats,kept=len(output))))


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('stage',choices=['two','lengths','spectra'])
    p.add_argument('cores',type=Path)
    p.add_argument('out',type=Path)
    p.add_argument('report',type=Path)
    p.add_argument('--sizes',type=Path)
    p.add_argument('--tables',type=Path)
    a = p.parse_args()
    if a.stage!='two' and not a.sizes or a.stage=='spectra' and not a.tables:
        p.error('the selected stage requires --sizes and the spectra stage also requires --tables')
    audit(a)
