"""Exact capacities for the binary alphabet, including the definition with k greater than q."""
from functools import lru_cache
from itertools import combinations, product
import json


def descendants(w):
    return {tuple(w[i] for i in ix) for ix in combinations(range(len(w)),5)}


def binary_capacity(n):
    words=["".join(w) for w in product("01",repeat=n) if all(w.count(a)<=4 for a in "01")]
    masks=[sum(1<<int("".join(s),2) for s in descendants(w)) for w in words]
    # A nonempty column of the packing cannot appear twice. A proper superset
    # can always be replaced by an available smaller column with the same weight.
    minimal=[]
    for i in sorted(range(len(words)),key=lambda i:(masks[i].bit_count(),words[i])):
        if not any(masks[j]&masks[i]==masks[j] for j in minimal):
            minimal.append(i)
    neighbors=[sum(1<<h for h,j in enumerate(minimal) if not masks[j]&masks[i]) for i in minimal]

    @lru_cache(None)
    def optimum(bits):
        if not bits:
            return ()
        choices=[i for i in range(len(minimal)) if bits>>i&1]
        if all((neighbors[i]&bits).bit_count()==len(choices)-1 for i in choices):
            return tuple(choices)
        i=min(choices,key=lambda v:(bits&neighbors[v]).bit_count())
        without=optimum(bits^(1<<i))
        if (bits&neighbors[i]).bit_count()+1<=len(without):
            return without
        with_i=(i,)+optimum(bits&neighbors[i])
        return max(without,with_i,key=len)
    best=optimum((1<<len(minimal))-1)
    witness=[words[minimal[i]] for i in best]
    assert all(not(descendants(a)&descendants(b)) for a,b in combinations(witness,2))
    return dict(n=n,capacity=len(witness),words=witness,candidates=len(words),
                minimal_shadows=len(minimal),visited=optimum.cache_info().misses)


if __name__=="__main__":
    for n in range(5,9):
        print(json.dumps(binary_capacity(n)))
