"""Replay the quartic block composition over the integer cyclic group ring.

Run python -B quartic.py. WORDS_9 can be truncated to any alphabet of
size 5 through 9 by dropping optional letters F,G,H,I.
"""
from collections import Counter
from itertools import combinations
from math import comb, prod
from random import Random
import json

WORDS_9 = ("IIBGDDAABCCHH", "HHEFCCAAEDDII", "DGGBBIADEEFF", "CFFEEHACBBGG")
SEED = ("0120", "110022", "220011")


def quartic_blocks(k):
    blocks = set()
    omitted = Counter()
    for triple in combinations(range(k), 3):
        fourth = -sum(triple) % k
        if fourth in triple:
            omitted.update(triple)
        else:
            blocks.add(tuple(sorted((*triple, fourth))))
    assert 12*len(blocks) + sum(omitted.values()) == 3*comb(k,3)
    assert max(omitted.values(), default=0) <= 3*k
    return sorted(blocks)


def key(k, block, v):
    # X^(-v) times the product of (X^v - X^u) for u in B except v.
    coeff = [0] * k
    coeff[-v % k] = 1
    for u in block:
        if u != v:
            coeff = [coeff[(i-v) % k] - coeff[(i-u) % k] for i in range(k)]
    return tuple(coeff)


def triple_key(triple, v):
    return prod(v-u for u in triple if u != v)


def local_words(budget, rng):
    if 5 <= budget <= 9:
        drop = set("FGHI"[budget-5:])
        words = [tuple(c for c in w if c not in drop) for w in WORDS_9]
    elif budget in (4, 12):
        pieces = [[] for _ in range(4)]
        for face, triple in enumerate(combinations(range(4), 3)):
            for role, v in enumerate(triple):
                word = "00" if budget == 4 else SEED[role]
                pieces[v].append((triple_key(triple, v), tuple((face,c) for c in word)))
        words = [tuple(c for _,w in sorted(row) for c in w) for row in pieces]
    else:
        raise ValueError(budget)
    rng.shuffle(words)
    return words


def lcs(a, b):
    row = [0] * (1 + len(b))
    for x in a:
        previous = 0
        for j, y in enumerate(b, 1):
            old = row[j]
            row[j] = previous + 1 if x == y else max(row[j], row[j-1])
            previous = old
    return row[-1]


def build(k, budgets, seed):
    rng = Random(seed)
    blocks = quartic_blocks(k)
    keys = {(b,v):key(k,b,v) for b in blocks for v in b}
    comparisons = 0
    for i,j in combinations(range(k),2):
        common = [b for b in blocks if i in b and j in b]
        for b,c in combinations(common,2):
            dif_i = tuple(x-y for x,y in zip(keys[b,i],keys[c,i]))
            dif_j = tuple(x-y for x,y in zip(keys[b,j],keys[c,j]))
            assert any(dif_i) and dif_j == tuple(-x for x in dif_i)
            comparisons += 1
    if len(budgets) != len(blocks):
        raise ValueError("one type for each block")
    rng.shuffle(budgets)
    pieces = [[] for _ in range(k)]
    for i,(block,budget) in enumerate(zip(blocks,budgets)):
        for v,word in zip(block,local_words(budget,rng)):
            pieces[v].append((keys[block,v],i,[(i,c) for c in word]))
    words = [tuple(c for _,_,w in sorted(ps) for c in w) for ps in pieces]
    counts = [len(w) for w in words]
    assert sum(counts) == sum(24 if b==4 else 64 if b==12 else 5*b+5 for b in budgets)
    assert len(set().union(*map(set,words))) == sum(budgets)
    assert max((max(Counter(w).values(), default=0) for w in words), default=0) <= 2
    max_lcs = max(lcs(x,y) for x,y in combinations(words,2))
    assert max_lcs <= 2
    return dict(k=k, blocks=len(blocks), degenerate=comb(k,3)-4*len(blocks),
                q=sum(budgets), lengths=counts, max_lcs=max_lcs, comparisons=comparisons)


def main():
    reports = []
    types = (4,5,6,7,8,9,12)
    for b in types:
        words = local_words(b, Random(0))
        assert len(set().union(*map(set,words))) == b
        assert max(lcs(x,y) for x,y in combinations(words,2)) <= 2
    for k in range(4, 11):
        blocks = quartic_blocks(k)
        reports.append(build(k,[types[i % len(types)] for i in range(len(blocks))],61))
    print(json.dumps(reports, ensure_ascii=False,indent=2))


if __name__ == "__main__":
    main()

