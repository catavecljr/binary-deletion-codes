"""Place all four-load columns, keeping every incidence up to a relabeling of their rows."""
from collections import Counter
from itertools import combinations, permutations
from pathlib import Path
import argparse
import json

from k127_cases import INFO
from odd_unit_three import FACES


def row_extensions(rows, column):
    """Rows are their ordered frequency vectors in previously placed columns."""
    output = set()
    width = len(rows[0]) if rows else 0
    for old in range(min(4,len(rows))+1):
        for used in combinations(range(len(rows)),old):
            for values in set(permutations(map(int,column))):
                added=dict(zip(used,values))
                ext=tuple(sorted([r+(added.get(i,0),) for i,r in enumerate(rows)]
                                 +[(0,)*width+(x,) for x in values[old:]]))
                output.add(ext)
    return output


def anchor_data(rows):
    columns = list(zip(*rows)) if rows else []
    fee = [0]*len(rows)
    loads = Counter()
    for c in columns:
        order = sorted((a,v) for v,a in enumerate(c) if a)
        label = ''.join(str(x) for x,_ in order)
        _,_,units,mark = INFO[label]
        for i,(x,v) in enumerate(order):
            fee[v] += ((sum(i in t for t in mark)-1)*x) % 4
        for weight,t in zip(units,FACES):
            assert weight>0
            loads[tuple(sorted(order[i][1] for i in t))]+=weight
    return fee,loads


def point_budget(rows,spare):
    fees,loads = anchor_data(rows)
    low = {sum(1<<x for x in t):(w+3)//4 for t,w in loads.items()}
    for mask in range(1,1<<len(rows)):
        cost = sum(c for v,c in enumerate(fees) if mask>>v&1)
        cost += sum(z for t,z in low.items() if mask&t==t)
        if cost>3*mask.bit_count()+4*spare:
            return False
    return True


def permuted(row,perm):
    return tuple(row[i] for i in perm)


def canonical(rows,types):
    group = [p for p in permutations(range(len(types))) if all(types[j]==types[i] for j,i in enumerate(p))]
    return min(tuple(sorted(permuted(r,p) for r in rows)) for p in group)


def cover_shapes(rows, shapes):
    """Distinct anchor faces need distinct entries of the complete positive partition."""
    _,loads=anchor_data(rows)
    mins=sorted(((w+3)//4 for w in loads.values()),reverse=True)
    return [tuple(s) for s in shapes if len(s)>=len(mins) and
            all(z>=a for z,a in zip(sorted(s,reverse=True),mins))]


def geometry(row):
    types = tuple(t for t,n in row['types'].items() if all(INFO[t][2]) for _ in range(n))
    if row['types'].get('1134',0)>=2:
        return
    pool = {()}
    for j,t in enumerate(types):
        active=set()
        for old in pool:
            for child in row_extensions(old,t):
                if not cover_shapes(child,row['shapes']):
                    continue
                if not point_budget(child,row['spare']):
                    continue
                active.add(canonical(child,types[:j+1]))
        pool=active
    for rows in sorted(pool):
        shapes=cover_shapes(rows,row['shapes'])
        if shapes:
            yield dict(types=types,rows=rows,shapes=shapes)


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('arithmetic',type=Path)
    cli.add_argument('--out',type=Path)
    args=cli.parse_args()
    records=[]
    for i,line in enumerate(args.arithmetic.read_text(encoding='utf8').splitlines()):
        row=json.loads(line)
        for base in geometry(row):
            records.append(dict(profile=i,columns=row['types'],gap=row['gap'],spare=row['spare'],**base))
    if args.out:
        args.out.write_text(''.join(json.dumps(r)+'\n' for r in records),encoding='utf8')
    print(json.dumps(dict(placements=len(records),by_profile=Counter(r['profile'] for r in records),
                          max_rows=max(len(r['rows']) for r in records),partitions=sum(len(r['shapes']) for r in records))))
