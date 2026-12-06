"""Simple 3-graphs for the special length residues in M3-ALL-K."""
from collections import Counter
from itertools import chain
from math import comb


def residue_edges(k, n):
    if k < 4: raise ValueError('k must be at least 4')
    target = n % 3
    if target == 0: return []
    if k == 4:
        if target == 1: return [(0,1,2),(0,1,3),(0,2,3)]
        raise ValueError('target does not occur for the upper bound at k=4')
    if target == 2:
        if k%3 == 2:
            return [(0,1,2),(0,3,4)] + [(i,i+1,i+2) for i in range(5,k,3)]
        return [(i,i+1,i+2) for i in range(k%3,k,3)]
    if k%3 == 2:
        edges = [(0,1,2),(1,3,4),(2,3,4)]
        used = 5
    else:
        off = k%3
        edges = [tuple(i+off for i in edge) for edge in [(0,1,2),(3,4,5),(0,3,4),(1,2,5)]]
        used = 6+off
    for i in range(used,k,3):
        a,b,c = edges.pop()
        edges.extend([(a,i,i+1), (b,i+1,i+2), (c,i,i+2)])
    return edges


if __name__ == '__main__':
    cases=0
    for k in range(4,101):
        C=comb(k,3)
        for s in range(4*k,5*k):
            q=5*C+s
            n,r=divmod(6*q+9*C,k)
            H=residue_edges(k,n)
            deg=Counter(chain.from_iterable(H))
            assert len({tuple(sorted(edge)) for edge in H}) == len(H)
            assert all(len(set(edge))==3 and min(edge)>=0 and max(edge)<k for edge in H)
            assert all((n+(r if i==0 else 0)+deg[i])%3 == 0 for i in range(k))
            assert max(deg.values(),default=0)<=(3 if k==4 else 2)
            assert len(H)<=(3 if k==4 else 2*k//3)
            cases+=1
    print('checked',cases,'(k,q) pairs, 4<=k<=100, 4k<=s<5k')
