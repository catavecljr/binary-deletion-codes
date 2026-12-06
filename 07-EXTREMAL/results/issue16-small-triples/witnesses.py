"""Verify multiplicities, prefix-DP LCS, and disjoint length-five subsequence sets."""
from collections import Counter
from itertools import combinations
import json

WORDS = {
    2: ("0000111", "1111000", "1010101"),
    3: ("20202021111", "01010012222", "12121120000"),
    4: ("00001111332222", "22221133330000", "31023102310231"),
    5: ("0011110022333322", "4444231123000011", "3322221033104444"),
    7: ("6666555500001111332222", "4444222211333300006666", "3102310231023144445555"),
    10: ("9999888800001111222233334444555", "7777666655554444333322221111000",
         "3210432154325436666777788889999"),
}


def lcs(left, right):
    prev = [0] * (len(right)+1)
    for x in left:
        row = [0]
        for j,y in enumerate(right):
            row.append(prev[j]+1 if x==y else max(prev[j+1],row[j]))
        prev = row
    return prev[-1]


def shadow(q, word):
    codes = [{0}, set(), set(), set(), set(), set()]
    for a in map(int, word):
        for j in range(5,0,-1):
            codes[j].update(q*c+a for c in codes[j-1])
    return codes[5]


def verify(q, words):
    n = len(words[0])
    assert len(words)==3 and n>4
    for w in words:
        assert len(w)==n and all(0<=int(x)<q for x in w) and max(Counter(w).values()) <= 4
    pairs = [lcs(u,v) for u,v in combinations(words,2)]
    assert max(pairs) <= 4
    sets = [shadow(q,w) for w in words]
    intersections = [len(a&b) for a,b in combinations(sets,2)]
    assert intersections == [0,0,0]
    return dict(q=q,n=n,words=words,lcs=pairs,shadows=list(map(len,sets)),intersections=intersections)


if __name__=="__main__":
    for q,words in WORDS.items():
        print(json.dumps(verify(q,words)))
