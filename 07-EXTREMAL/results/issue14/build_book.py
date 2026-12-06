"""Construct all actual words and independently check the complete four-part template."""
from bisect import bisect_left
from collections import Counter,defaultdict
from hashlib import sha256
from itertools import combinations,product
from sys import argv
import json
import book


def encode(rows, names, words):
    for i,w in zip(names,words):
        rows[i].extend(w)


def inner_words(bits):
    rows = {(g,v):[] for g in range(4) for v in range(bits[g]+1)}
    if sum(bits) == 1:
        double = bits.index(1)
        labels = [(g,0) for g in range(4) if g != double] + [(double,0),(double,1)]
        encode(rows,labels,book.BOOK)
    elif not any(bits):
        encode(rows,list(rows),book.Q8)
    else:
        pieces = defaultdict(list)
        num_faces = 0
        for signs,roots in book.signed_blocks():
            names = [(g,v) for g,v in enumerate(signs) if v <= bits[g]]
            if len(names) == 4:
                seed = book.Q8
            elif len(names) == 3:
                seed = ("00",)*3 if num_faces%2 == 0 else book.CUBIC
                num_faces += 1
            else:
                continue
            for (g,v),w in zip(names,seed):
                order = book.key(roots[g],roots,32)
                pieces[g,v].append((order,signs,[(signs,a) for a in w]))
        for s in rows:
            rows[s] = [a for _,_,w in sorted(pieces[s]) for a in w]
    return rows


def lcs_pair(x, y):
    positions = defaultdict(list)
    for j,b in enumerate(y):
        positions[b].append(j)
    tails = []
    for a in x:
        for j in reversed(positions[a]):
            i = bisect_left(tails,j)
            if i == len(tails):
                tails.append(j)
            else:
                tails[i] = j
    return len(tails)


def main():
    k = int(argv[1]) if len(argv)>1 else 3
    pieces = defaultdict(list)
    alphabet = {}
    for i,j,l in product(range(k),repeat=3):
        indices = (i,j,l,(-i-j-l)%k)
        bits = tuple(int(t==0) for t in indices)
        roots = tuple((16*t+r)%(16*k) for t,r in zip(indices,book.OFFSETS))
        for (g,v),w in inner_words(bits).items():
            tokens = [alphabet.setdefault((indices,c),len(alphabet)) for c in w]
            pieces[g,indices[g],v].append((book.key(roots[g],roots,16*k),indices,tokens))
    words = {name:[a for _,_,w in sorted(ps) for a in w] for name,ps in pieces.items()}
    max_lcs = 0
    same_part = 0
    for (i,x),(j,y) in combinations(words.items(),2):
        if i[0] == j[0]:
            same_part += 1
            assert not set(x)&set(y)
        max_lcs = max(max_lcs,lcs_pair(x,y))
    q = len(alphabet)
    total = sum(map(len,words.values()))
    assert len(words)==4*(k+1)
    assert max_lcs==2 and max(max(Counter(x).values()) for x in words.values())==2
    table=book.template(k,False)
    assert q==table['q'] and total==table['W']
    serial = json.dumps([words[n] for n in sorted(words)],separators=(',',':')).encode('ascii')
    print(json.dumps(dict(K=k,q=q,W=total,words=len(words),same_part_pairs=same_part,
                          max_lcs=max_lcs,sha256=sha256(serial).hexdigest()),indent=2))

if __name__ == '__main__':
    main()
