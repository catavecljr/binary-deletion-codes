"""Construct the new examples without importing the integration-branch generator."""
from collections import Counter
from itertools import combinations
import json
from math import comb
from pathlib import Path
import sys

SQUARE = ("210321432", "000111222333444", "444333222111000")
EIGHT = ("11660234713555622", "52220005615777333444", "44433370772666511100")
FOUR = ("21032132", "000111222333", "333222111000")
SIX = ("000523145235", "1133555013222444", "44422255333111000")


def choose_windows(k, n, rem):
    if k == 4:
        return [[(0,1,2), (0,1,3), (0,2,3)]] if rem == 2 else [[]]
    need = [(n + (rem if i == 0 else 0)) % 3 for i in range(k)]
    result = []
    first = 0
    while first < k:
        end = first + 5 if k-first > 7 else k
        wanted = need[first:end]
        if end != k:
            wanted = wanted[:3] + [(-sum(wanted[:3])) % 3, 0]
        edges = list(reversed(list(combinations(range(first,end),3))))
        for size in range(5):
            found = next((part for part in combinations(edges,size)
                          if all((-sum(v in t for t in part)) % 3 == wanted[v-first]
                                 for v in range(first,end))), None)
            if found is not None:
                break
        else:
            raise ValueError("unreachable window")
        result.append(list(found))
        for t in found:
            for v in t:
                need[v] = (need[v]+1) % 3
        first = end if end==k else first+3
    assert not any(need)
    return result


def short_roles(k, triples):
    # Match each triple to one of the prescribed floor/ceiling short-role slots.
    count, extra = divmod(len(triples),k)
    slots = [v for v in range(k) for _ in range(count + (v < extra))]
    owner = {}
    def match(triple, seen):
        for j,v in enumerate(slots):
            if v not in triple or j in seen:
                continue
            seen.add(j)
            if j not in owner or match(owner[j], seen):
                owner[j] = triple
                return True
        return False
    for t in triples:
        if not match(t, set()):
            raise ValueError("role matching failed")
    return {t:slots[j] for j,t in owner.items()}


def build(k, q, local=None, special=False):
    n, rem = divmod(6*q+9*comb(k,3), k)
    triples = list(combinations(range(k),3))
    windows = [] if local is not None or special else choose_windows(k,n,rem)
    switched = {t for window in windows for t in window}
    assert len(switched)==sum(map(len,windows))
    roles = short_roles(k,triples)
    groups = [[] for _ in range(k)]
    e = 0
    for t in triples:
        if local is not None:
            ws = local[t]
        elif special:
            ws = {(0,1,2):(FOUR[1],FOUR[2],FOUR[0]),(0,1,3):(FOUR[1],FOUR[2],FOUR[0]),
                  (0,2,3):(SIX[1],SIX[0],SIX[2]),(1,2,3):(SIX[1],SIX[2],SIX[0])}[t]
        else:
            seed = EIGHT if t in switched else SQUARE
            vs = [roles[t]] + sorted(set(t)-{roles[t]},reverse=True)
            ws = [seed[vs.index(v)] for v in t]
        alpha = sorted(set().union(*map(set,ws)))
        labels = {x:e+j for j,x in enumerate(alpha)}
        e += len(alpha)
        for v,w in zip(t,ws,strict=True):
            j,l = (i for i in t if i != v)
            x = lambda i: (i+1)**2
            key = -(x(v)-x(j))*(x(v)-x(l))
            groups[v].append((key,t,[labels[a] for a in w]))
    core = [[a for _,_,w in sorted(g) for a in w] for g in groups]
    s = q-e
    degree = [max(0,(n-len(w)+2)//3) for w in core]
    if s<0 or sum(degree)>2*s or max(degree)>s:
        raise ValueError((k,q,n,list(map(len,core)),e,degree))
    while sum(degree)<2*s:
        degree[degree.index(min(degree))] += 1
    left, right = ([[] for _ in core] for _ in range(2))
    remaining = degree.copy()
    edges = []
    for label in range(e,q):
        i,j = sorted(sorted(range(k),key=lambda v:(-remaining[v],v))[:2])
        assert remaining[i] and remaining[j]
        remaining[i] -= 1
        remaining[j] -= 1
        left[i].extend([label]*3)
        right[j].extend([label]*3)
        edges.append([i,j])
    assert not any(remaining)
    words = [(a+b+c[::-1])[:n] for a,b,c in zip(left,core,right,strict=True)]
    lcs = []
    for a,b in combinations(words,2):
        dp = [0]*(len(b)+1)
        for token in a:
            prev = dp.copy()
            for j,other in enumerate(b,1):
                dp[j] = prev[j-1]+1 if token==other else max(prev[j],dp[j-1])
        lcs.append(dp[-1])
    assert max(lcs)<=3 and all(len(w)==n and max(Counter(w).values())<=3 and set(w)<=set(range(q)) for w in words)
    return dict(k=k,q=q,n=n,remainder=rem,windows=windows,core_alphabet=e,core_lengths=list(map(len,core)),
                pad_degree=degree,pad_edges=edges,pair_lcs=lcs,extra_words=words)


def main():
    out = Path(sys.argv[1])
    for k,q in [(4,20),(4,21),(4,37),(8,314)]:
        cert = build(k,q,special=(q==21))
        if k==8:
            w1,w2=cert["windows"]
            assert w1 and w2 and {v for t in w1 for v in t}&{v for t in w2 for v in t}
        if q==37:
            assert cert["remainder"]==2
        print(json.dumps({key:v for key,v in cert.items() if key not in ("extra_words","pad_edges")}))
        (out/f"k{k}-q{q}.json").write_text(json.dumps(cert,separators=(",",":"))+"\n",encoding="utf-8")


if __name__=="__main__":
    main()
