"""Check finite consequences and compare the independent lift examples with the handoff checker."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import json
import sys


def lcs(a, b):
    masks = {}
    for j, symbol in enumerate(a):
        masks[symbol] = masks.get(symbol,0) | (1<<j)
    state = 0
    for symbol in b:
        match = state | masks.get(symbol,0)
        state = match & ~(match-((state<<1)|1))
    return state.bit_count()


def verify(words, q, m, n):
    values = [lcs(a,b) for a,b in combinations(words,2)]
    assert n>m and max(values)<=m
    for w in words:
        assert len(w)==n and set(w)<=set(range(q)) and max(Counter(w).values())<=m
    return values


def main():
    out = Path(sys.argv[1])
    sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"lift"))
    from lift import check as baseline_check
    for k,q in [(4,20),(4,21),(4,37),(8,314)]:
        r = json.loads((out/f"k{k}-q{q}.json").read_bytes())
        baseline_check(r)
        assert verify(r["extra_words"],q,3,r["n"])==r["pair_lcs"]
    print("four independent examples accepted by the pinned lift checker")
    original = json.loads((out/"k4-q20.json").read_bytes())["extra_words"]
    words = [[x for x in w if x != 19][:36] for w in original]
    cert = dict(q=19,k=4,m=3,n=36,extra_words=words,pair_lcs=verify(words,19,3,36))
    (out/"k4-q19-lower.json").write_text(json.dumps(cert)+"\n",encoding="utf-8")
    print("q=19 k=4 n=36 LCS",cert["pair_lcs"])
    w = [i for i in range(6) for _ in range(4)]
    print("q=6 m=4 n=22 two extras LCS",verify([w[:22],w[::-1][:22]],6,4,22))
    long = [i for i in range(7) for _ in range(4)]
    short = [3+i-j for i in range(4) for j in range(4)]
    e12 = [i for i in range(7,10) for _ in range(4)]
    e13 = [i for i in range(10,13) for _ in range(4)]
    words = [e12+e13+short,long+e12[::-1],long[::-1]+e13[::-1]]
    for q in (13,16,19):
        n = (8*q+16)//3
        print("m=4 k=3",q,n,verify(words,q,4,n))
        words = [[q+i]*4+w+[q+(i-1)%3]*4 for i,w in enumerate(words)]


if __name__=="__main__":
    main()
