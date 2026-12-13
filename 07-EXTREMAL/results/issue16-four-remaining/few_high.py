"""Replay the one-, two- and three-universal-symbol reductions at q=14 and 18."""

import argparse
from collections import Counter
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, combinations_with_replacement, permutations, product
import json
from pathlib import Path
import sys

IND = tuple(range(4))
PERMS = tuple(permutations(IND))
N3 = (0, 4, 7, 11, 14, 16, 20, 22, 26, 29, 31)
RIGID = {0: (), 1: (4,), 2: (3, 4), 3: (3, 3, 4),
         4: (2, 3, 3, 4), 5: (2, 2, 3, 3, 4)}
NEAR = {(4, (13, 14, 16)), (4, (14, 14, 15)), (5, (17, 17, 19))}
EXTRA = {(4, (13, 15, 15)), (5, (15, 19, 19))}
CORES = '699481d5571aa1c393ac653ecc53c99afeacbaaa7fb23b705eba78786f280830'


def benefit(f):
    return sum(min(f, t) for t in (1, 3, 5, 7))


@lru_cache(None)
def face_cap(f, parts):
    cap = benefit(f)
    gains = tuple(sum(c)-8 for c in parts)
    for k in range(1, len(parts)+1):
        for subset in combinations(gains, k):
            cap = min(cap, benefit(f+k)-sum(subset))
    for j in range(5):
        cap = min(cap, j*f+(4-j)**2-sum(max(0,x-j) for x in gains))
    room3 = max(0,3-sum(x>=3 for x in gains))
    room4 = max(0,1-sum(x>=4 for x in gains))
    return min(cap, (64-sum(map(rank,parts)))//4, 2*f+min(f,room3)+min(f,room4))


@lru_cache(None)
def length_ok(f, lens, strict, ordinary_nine=False):
    if lens[0]<f or lens[-1]>4*f or sum(lens)>8*f+benefit(f):
        return False
    if f<=7 and sum(lens)==8*f+benefit(f) and lens!=(benefit(f),4*f,4*f):
        return False
    loss = 16+8*f-sum(lens)
    if sum((4*f-x)//4 for x in lens)<3-loss or (f,lens) in NEAR or strict and (f,lens) in EXTRA:
        return False
    for e in range(len(N3)-f):
        goal = N3[f+e]+1-int(not ordinary_nine and f+e==9 and e>0)
        needs = [max(0,(goal-x+3)//4) for x in lens]
        if max(needs)<=e and sum(needs)<=2*e:
            return False
    return True


def projections(high):
    return tuple(tuple(tuple(c[i] for i in IND if i!=d) for c in high) for d in IND)


def line_of(high, fs, room):
    return ' '.join([''.join(map(str,c)) for c in high]+list(map(str,fs))+[str(room)])


def read_sizes(path, h):
    for line in path.read_text().splitlines():
        tokens = line.split()
        assert len(tokens)==h+5
        yield tuple(tuple(map(int,x)) for x in tokens[:h]), tuple(map(int,tokens[h:h+4])), int(tokens[-1])


def small_sizes(q, n, h, stats):
    for row in combinations_with_replacement(tuple(product(range(1,5),repeat=h)),4):
        if h==2 and row>tuple(sorted(pair[::-1] for pair in row)):
            continue
        stats['orbits']+=1
        if h==2 and not binary_ok(row):
            continue
        stats['binary']+=1
        high = tuple(zip(*row))
        parts = projections(high)
        order = [p for p in PERMS if tuple(row[i] for i in p)==row or
                 h==2 and tuple(row[i][::-1] for i in p)==row]
        maxface = [q-h-(n-sum(r)+3)//4 for r in row]
        for fs in product(*(range(x+1) for x in maxface)):
            if sum(fs)>q-h or any(tuple(fs[i] for i in p)<fs for p in order):
                continue
            caps = tuple(benefit(f) if h==1 else face_cap(f,p) for f,p in zip(fs,parts))
            room = 8*(q-h)+sum(map(sum,high))+sum(caps)-4*n
            if room>=0:
                yield high,fs,room


@lru_cache(8000)
def sparse_tails(deficits, columns, first=(0,0,0,0)):
    if not columns:
        return ((),) if not any(deficits) else ()
    if max(deficits)>4*columns or sum((x+3)//4 for x in deficits)>2*columns:
        return ()
    candidates=product(*(range(max(0,v-4*(columns-1)),min(4,v)+1) for v in deficits))
    out=[]
    for col in candidates:
        if col<first or sum(x>0 for x in col)>2:
            continue
        remaining=tuple(x-y for x,y in zip(deficits,col))
        out.extend((col,)+tail for tail in sparse_tails(remaining,columns-1,col))
    return tuple(out)


def run(a):
    global binary_ok, canonical, embedding, profile, fmt, rank, rows, layers
    results = a.results.resolve()
    sys.path[:0] = [str(a.helpers.resolve() if a.helpers else results/'issue16-four-certificates'),
                    str(results/'issue16-four-small'),str(results/'issue16-three')]
    from dense_counts import binary_ok
    from face_odd_cases import layers, rows
    from q16_reduction import rank
    from q9_search import canonical, embedding, fmt, profile

    raw = sorted(a.cores.read_text().splitlines())
    digest = sha256(('\n'.join(raw)+'\n').encode()).hexdigest()
    assert len(raw)==len(set(raw))==185 and digest==CORES
    bad = [(profile(s),s) for s in sorted(raw,key=lambda s:(len(s),s))]
    used = set()
    @lru_cache(40000)
    def possible(cols):
        if not layers(cols):
            return False
        for core,name in bad:
            if len(core)>len(cols):
                break
            if embedding(core,cols):
                used.add(name)
                return False
        return True

    @lru_cache(60000)
    def lengths(f, p, total, mode):
        options=[]
        for x in range(f,4*f+1):
            for y in range(max(f,total-x-4*f),min(4*f,total-x-f)+1):
                w=x,y,total-x-y
                if mode!='lengths' and f in RIGID and total==8*f+benefit(f):
                    short=w.index(min(w))
                    private=tuple(tuple(b if j==short else 4 for j in range(3)) for b in RIGID[f])
                    if not possible(canonical(private+p)):
                        continue
                good=all(length_ok(f+k,tuple(sorted(v+sum(c[i] for c in subset)
                                for i,v in enumerate(w))),mode!='lengths',a.length is not None)
                         for k in range(len(p)+1) for subset in combinations(p,k))
                if good:
                    options.append(w)
        return tuple(options)

    @lru_cache(7000)
    def spectra(f,p,w):
        ordered={tuple(sorted(zip(*z))) for z in product(*(rows(f,t) for t in w))}
        return tuple(s for s in sorted(ordered) if possible(canonical(p+s)))

    q,n,h=a.q,{12:35,14:40,18:50}[a.q],a.h
    if a.length is not None:
        assert (q,h,a.length)==(14,1,39)
        n=a.length
    stats=Counter()
    table_groups=[]
    lines=[]
    inputs=read_sizes(a.sizes,h) if a.sizes else small_sizes(q,n,h,stats)
    for high,fs,room in inputs:
        stats['sizes']+=1
        parts=projections(high)
        if h>=3:
            if any(not binary_ok(tuple(sorted(zip(c,b)))) for c,b in combinations(high,2)):
                continue
            stats['binary_sizes']+=1
            if any(not possible(canonical(p)) for p in parts):
                continue
            stats['high_faces']+=1
        caps=tuple(benefit(f) if h==1 else face_cap(f,p) for f,p in zip(fs,parts))
        assert room==8*(q-h)+sum(map(sum,high))+sum(caps)-4*n
        e=q-h-sum(fs)
        assert e>=0
        groups=[]
        for d,(f,p,cap) in enumerate(zip(fs,parts,caps)):
            domain=[]
            for loss in range(room+1):
                for w in lengths(f,p,8*f+cap-loss,a.mode):
                    shifted=w[:d]+(0,)+w[d:]
                    for priv in spectra(f,p,w) if a.mode=='spectra' else [()]:
                        domain.append((loss,shifted,tuple(c[:d]+(0,)+c[d:] for c in priv)))
            if not domain:
                break
            groups.append(domain)
        if len(groups)!=4:
            continue
        stats['local']+=1
        order=sorted(IND,key=lambda d:len(groups[d]))
        tables=set()

        def visit(k,acc,columns,cost):
            if k==4:
                needs=tuple((n-x+3)//4 for x in acc)
                if max(needs)>e or sum(needs)>2*e:
                    return False
                if a.mode=='spectra':
                    found=False
                    for tail in sparse_tails(tuple(n-x for x in acc),e):
                        complete=columns+tail
                        if h>=4 and any(not binary_ok(tuple(sorted(zip(c,b)))) for c,b in combinations(complete,2)):
                            continue
                        table=min(tuple(sorted(tuple(c[i] for i in p) for c in complete)) for p in PERMS)
                        tables.add(fmt(table))
                        found=True
                    return found
                return True
            d=order[k]
            found=False
            for loss,w,cols in groups[d]:
                if cost+loss>room:
                    continue
                nxt=tuple(x+y for x,y in zip(acc,w))
                if any(v>n or v+4*(e+sum(fs[t] for t in order[k+1:] if t!=i))<n for i,v in enumerate(nxt)):
                    continue
                if visit(k+1,nxt,columns+cols,cost+loss):
                    found=True
                    if a.mode!='spectra':
                        return True
            return found

        if visit(0,tuple(map(sum,zip(*high))),high,0):
            line=line_of(high,fs,room)
            lines.append(line)
            if a.mode=='spectra':
                table_groups.append(dict(size=line,tables=sorted(tables)))
    all_tables=sorted({s for event in table_groups for s in event['tables']})
    if a.tables:
        a.tables.write_bytes(''.join(s+'\n' for s in all_tables).encode())
    a.out.write_bytes(''.join(s+'\n' for s in lines).encode())
    summary=dict(q=q,n=n,h=h,mode=a.mode,counts=stats,surviving_sizes=len(lines),tables=len(all_tables))
    a.report.write_text(json.dumps(dict(**summary,table_groups=table_groups,negative=sorted(used)),indent=2)+'\n')
    print(json.dumps(summary))


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('results',type=Path)
    ap.add_argument('cores',type=Path)
    ap.add_argument('q',type=int,choices=[12,14,18])
    ap.add_argument('h',type=int,choices=[1,2,3,4])
    ap.add_argument('mode',choices=['lengths','rigid','spectra'])
    ap.add_argument('out',type=Path)
    ap.add_argument('report',type=Path)
    ap.add_argument('--sizes',type=Path)
    ap.add_argument('--tables',type=Path)
    ap.add_argument('--helpers',type=Path,help='optional explicit directory with face_odd_cases.py and q16_reduction.py')
    ap.add_argument('--length',type=int,choices=[39],help='one-high fourteen-letter lower endpoint')
    args=ap.parse_args()
    if args.h>=3 and args.sizes is None or args.mode=='spectra' and args.tables is None:
        ap.error('at least three universal symbols require --sizes, spectra require --tables')
    run(args)
