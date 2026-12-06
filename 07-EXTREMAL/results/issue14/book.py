"""Exact checks for the two-level book construction, Python standard library."""
from collections import Counter
from itertools import combinations, product
from math import prod
import json

Q9 = ("IIBGDDAABCCHH", "HHEFCCAAEDDII", "DGGBBIADEEFF", "CFFEEHACBBGG")
Q8 = tuple(w.replace("I", "") for w in Q9)
BOOK15 = ("44ccb5aaB2ZZbAABCC11", "33E11CCAAEZZeaacce6446", "e6eZ22BBAabbZ55E3E",
        "C1EE3AC3BB22", "55b66bc4aeec")
BOOK = tuple(w.replace("6", "") for w in BOOK15)
CUBIC = ("0120", "110022", "220011")
OFFSETS = (1, 2, 4, -7)


def word_check(words):
    if max(max(Counter(w).values()) for w in words) > 2:
        raise ValueError("repeated more than twice")
    triples = [set(combinations(w,3)) for w in words]
    if any(x & y for x,y in combinations(triples,2)):
        raise ValueError("two words share a triple")
    return len(set().union(*map(set,words))), sum(map(len,words))


def key(v, roots, order):
    """Coefficient vector of X^{-v} times the derivative in Z[X]/(X^order-1)."""
    poly = [0] * order
    poly[-v % order] = 1
    for u in roots:
        if u != v:
            poly = [poly[(i-v)%order] - poly[(i-u)%order] for i in range(order)]
    return tuple(poly)


def inverse_keys(blocks, order):
    pair_keys = {}
    for roots in blocks:
        assert len(set(roots)) == 4 and sum(roots)%order == 0
        keys = {i:key(i,roots,order) for i in roots}
        for i,j in combinations(sorted(roots),2):
            saved = pair_keys.setdefault((i,j),[])
            for a,b in saved:
                assert a != keys[i] and b != keys[j]
                assert all(x-u==v-y for x,y,u,v in zip(a,b,keys[i],keys[j]))
            saved.append((keys[i],keys[j]))
    return sum(len(v)*(len(v)-1)//2 for v in pair_keys.values())


def signed_blocks():
    for signs in product(range(2), repeat=4):
        if sum(signs)%2 == 0:
            yield signs, tuple((e+16*s)%32 for s,e in zip(signs,OFFSETS))


def support_budget(cloned):
    if sum(cloned)==0:
        return 4, *word_check(Q8)
    if sum(cloned)==1:
        return 7, *word_check(BOOK)
    full = faces = 0
    for signs,_ in signed_blocks():
        present = sum(bit == 0 or eligible for bit,eligible in zip(signs,cloned))
        full += present==4
        faces += present==3
    assert faces % 2 == 0
    return (4*full+faces, 8*full+2*faces, 45*full+11*faces)


def template(k, check_order):
    options = {bits:support_budget(bits) for bits in product((0,1),repeat=4)}
    counts = Counter()
    totals = [0,0,0]
    blocks = []
    for i,j,l in product(range(k),repeat=3):
        indices = (i,j,l,(-i-j-l)%k)
        clone = tuple(int(v==0) for v in indices)
        counts[sum(clone)] += 1
        for j,val in enumerate(options[clone]):
            totals[j] += val
        if check_order:
            blocks.append(tuple((16*v+r)%(16*k) for r,v in zip(OFFSETS,indices)))
    triples, q, length_sum = totals
    assert triples == 4*(k+1)**3 and q == 2*triples
    advantage4 = 4*(length_sum-4*q)-13*triples
    assert advantage4 == 4*(k-1)*(k-8)
    return dict(K=k,counts=sorted(counts.items()),T=triples,q=q,W=length_sum,
                G=length_sum-4*q,gain4=advantage4,
                checked_order=inverse_keys(blocks,16*k) if check_order else None)


def main():
    assert word_check(Q8) == (8,45)
    assert word_check(BOOK) == (14,79)
    assert not set(BOOK[3]) & set(BOOK[4])
    assert word_check(CUBIC) == (3,16)
    q5 = tuple("".join(a for a in w if a not in "FGHI") for w in Q9)
    book9 = tuple("".join(a for a in w if not a.isdigit()) for w in BOOK15)
    assert word_check(q5)==(5,30) and word_check(Q9)==(9,50)
    assert word_check(book9)==(9,54) and word_check(BOOK15)==(15,84)
    assert not set(BOOK15[3]) & set(BOOK15[4])
    report = template(18, False)
    counts = dict(report["counts"])
    ends = [(sum(counts[j]*v for j,v in zip((0,1,2,4),q)),
             sum(counts[j]*v for j,v in zip((0,1,2,4),w))) for q,w in
            [((5,9,14,40),(30,54,84,240)), ((9,15,30,72),(50,84,164,400))]]
    assert [q for q,w in ends]==[34465,61221]
    assert all(4*(w-5*q)==5*report["T"]+680 for q,w in ends)
    print(json.dumps(dict(book=BOOK,book_lengths=list(map(len,BOOK)),
                          sign_comparisons=inverse_keys([b for _,b in signed_blocks()],32),
                          endpoint_budgets_and_lengths=ends,templates=[template(3,True),report]),indent=2))

if __name__ == "__main__":
    main()
