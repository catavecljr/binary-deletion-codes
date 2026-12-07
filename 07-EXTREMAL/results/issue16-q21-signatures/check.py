"""Rebuild the reduction and verify the published trees using Python's standard library."""

import argparse
from collections import Counter
from hashlib import sha256
from itertools import combinations, combinations_with_replacement, permutations, product
import json
from pathlib import Path

from geometry import anchors, cols, compatible, cost, faces, model
from injection import Target, check_injection
from signature import condition

HERE = Path(__file__).resolve().parent
CORE_DIGEST = '699481d5571aa1c393ac653ecc53c99afeacbaaa7fb23b705eba78786f280830'
SIGS = tuple(product(range(-1, 3), repeat=3))
PRIMARY = cols('244 244 344 344 444')


def prerequisites():
    raw = (HERE / 'obstructions.txt').read_bytes().replace(b'\r\n', b'\n')
    assert sha256(raw).hexdigest() == CORE_DIGEST
    bans = tuple(cols(s) for s in raw.decode('ascii').splitlines())
    assert len(bans) == len(set(bans)) == 185
    assert cols('244 424 444') in bans
    for c in product(range(5), repeat=4):
        assert min(cost(c)) >= 0
    seeds = faces(0)
    live = []
    for table in sorted(seeds):
        test = Target(table)
        for small in bans:
            if len(small) > len(table):
                continue
            hit = test.embedding(small)
            if hit:
                check_injection(small, table, *hit)
                break
        else:
            live.append(table)
    assert len(seeds) == 26 and live == [PRIMARY]
    # Four distinct heavy projections would dominate four permutations of 344.
    # This exhausts the additional per-face capacity used in the charge vector.
    heavy_orientations = sorted(set(permutations((3, 4, 4))))
    for shape in combinations_with_replacement(heavy_orientations, 4):
        target = Target(shape)
        assert any(target.embedding(b) for b in bans if len(b) <= 4)
    groups = [fixed for fixed, _ in anchors()]
    original = [cols(s) for s in (HERE / 'original-anchors.txt').read_text().splitlines()]
    assert groups == original and len(groups) == 17
    return bans, groups


def integer(value):
    assert type(value) is int
    return value


def check_tree(node, fixed, data, bans, low, high):
    """Check each node on its actual box, independently of the generator's shift/replay."""
    variables, _, equal, totals, limits, capacities = data
    assert len(low) == len(high) == len(variables)
    assert all(0 <= l <= h for l, h in zip(low, high))
    assert isinstance(node, dict) and 'open' not in node
    def dot(a, b):
        assert len(a) == len(b)
        return sum(x*y for x,y in zip(a,b))
    if 'unit' in node:
        assert set(node) == {'unit'}
        kind, index = node['unit']; integer(index)
        if kind == 'upper':
            assert 0 <= index < len(limits) and dot(limits[index], low) > capacities[index]
        else:
            assert kind == 'equality' and 0 <= index < len(equal)
            assert totals[index] < dot(equal[index], low) or totals[index] > dot(equal[index], high)
        return Counter(unit=1)
    if 'dual' in node:
        assert set(node) == {'dual'}
        d = node['dual']; alpha = list(map(integer, d['alpha']))
        assert len(alpha) == len(equal) and len(totals) == len(equal)
        cut = {}
        for i, v in d['penalties']:
            assert 0 <= integer(i) < len(limits) and integer(v) > 0 and i not in cut
            cut[i] = v
        assert len(limits) == len(capacities)
        rhs = dot(alpha, totals) - sum(w*capacities[i] for i,w in cut.items())
        coeff = [sum(a*row[j] for a,row in zip(alpha,equal))-sum(w*limits[i][j] for i,w in cut.items())
                 for j in range(len(variables))]
        largest = sum(w*(h if w>=0 else l) for w,l,h in zip(coeff,low,high))
        assert rhs - largest == integer(d['margin']) > 0
        return Counter(dual=1)
    children = []
    if 'split' in node:
        assert set(node) == {'split','children'}
        i, k = map(integer, node['split'])
        assert 0 <= i < len(low) and low[i] <= k < high[i]
        first = high.copy(); first[i] = k
        second = low.copy(); second[i] = k+1
        children = [(low, first), (second, high)]
        stats = Counter(split=1)
    else:
        assert set(node) == {'forbidden','counts','children'}
        requested = {}
        for i, value in node['counts']:
            assert 0 <= integer(i) < len(low) and 1 <= integer(value) <= high[i] and i not in requested
            requested[i] = value
        tags = [None]*len(fixed) + [i for i in range(len(low)) for _ in range(requested.get(i,0))]
        table = list(fixed) + [variables[i] for i in tags[len(fixed):]]
        cert = node['forbidden']
        if 'binary' in cert:
            x,y = map(integer,cert['binary']); labels = (x,y)
            assert 0 <= x < y < len(table) and not compatible(table[x], table[y])
        else:
            j=integer(cert['ban']); assert 0 <= j < len(bans)
            labels=list(map(integer,cert['labels']))
            check_injection(bans[j],table,list(map(integer,cert['rows'])),labels)
        needed=Counter(tags[z] for z in labels if tags[z] is not None)
        prefix=low.copy()
        for i,m in sorted(needed.items()):
            if prefix[i]>=m:
                continue
            assert m <= high[i]
            stop=high.copy(); stop[i]=m-1; children.append((prefix,stop))
            prefix=prefix.copy(); prefix[i]=m
        stats=Counter(forbidden=1)
    assert len(children)==len(node['children'])
    for child,(l,h) in zip(node['children'],children):
        stats.update(check_tree(child,fixed,data,bans,l,h))
    return stats


def anchor_text(a):
    return ' '.join(''.join(map(str,c)) for c in a)


def replay_one(path,index,anchors_,bans):
    record=json.loads(path.read_bytes()); fixed=anchors_[index]
    assert record['index']==index and cols(record['anchor'])==fixed
    rows=record['cells']
    assert [tuple(r['signature']) for r in rows]==list(SIGS)
    base=model(21,57,anchor_text(fixed),bans)
    nodes=Counter(); classes=Counter()
    for r,sig in zip(rows,SIGS):
        d=condition(base,fixed,sig); tree=r['tree']
        if d is None:
            assert tree=={'domain':True}
            nodes['domain']+=1;classes['domain']+=1
        else:
            count=check_tree(tree,fixed,d,bans,[0]*len(d[1]),d[1]);nodes.update(count)
            classes['tree' if 'children' in tree else next(iter(tree))]+=1
    return dict(index=index,anchor=record['anchor'],cells=len(rows),roots=dict(classes),nodes=dict(nodes))


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('certificates',type=Path)
    p.add_argument('--indices',nargs='+',type=int,default=list(range(17)))
    a=p.parse_args();bans,groups=prerequisites();assert len(set(a.indices))==len(a.indices)
    results=[replay_one(a.certificates/f'anchor-{i:02d}.json',i,groups,bans) for i in a.indices]
    for r in results: print(json.dumps(r,sort_keys=True))
    print(json.dumps(dict(anchors=len(results),signature_cells=sum(r['cells'] for r in results),open=0),sort_keys=True))


if __name__=='__main__':
    main()
