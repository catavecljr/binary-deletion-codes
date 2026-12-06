"""Reconstruct split-grid words and check all pairwise LCS using bitsets."""
from collections import Counter, deque
from itertools import combinations
from math import comb
import argparse
import json


def block_words(m, transfer):
    """Word order is positive transfer, negative transfer, short."""
    rising = []
    falling_blocks = []
    for letter in range(2*m-1):
        if letter == m-1 and transfer:
            rising.extend([letter]*m + [2*m-1]*transfer)
            falling_blocks.append([letter]*(m-transfer) + [2*m-1]*m)
        else:
            rising.extend([letter]*m)
            falling_blocks.append([letter]*m)
    falling = [a for block in reversed(falling_blocks) for a in block]
    short = []
    for i in range(m):
        for j in range(m):
            letter = m-1+i-j
            if i == j and transfer:
                short.append(2*m-1)
            short.append(letter)
    return rising, falling, short


def balanced_roles(k, triples):
    """Find an assignment between floor and ceiling of one third of incidence."""
    incidence = Counter(i for triple in triples for i in triple)
    slots = [[] for _ in range(k)]
    optional = []
    hosts = []
    for vertex in range(k):
        lower, remainder = divmod(incidence[vertex], 3)
        for _ in range(lower + bool(remainder)):
            slots[vertex].append(len(hosts))
            hosts.append(vertex)
        if remainder:
            optional.append(slots[vertex][-1])
    candidates = [[slot for vertex in triple for slot in slots[vertex]] for triple in triples]
    candidates.extend([optional]*(len(hosts)-len(triples)))
    seat = [None]*len(hosts)
    for entrant in range(len(candidates)):
        queue = deque([entrant])
        incoming = {entrant: None}
        predecessor = {}
        while queue:
            current = queue.popleft()
            vacant = None
            for slot in candidates[current]:
                if slot in predecessor:
                    continue
                predecessor[slot] = current
                occupant = seat[slot]
                if occupant is None:
                    vacant = slot
                    break
                if occupant not in incoming:
                    incoming[occupant] = slot
                    queue.append(occupant)
            if vacant is not None:
                break
        else:
            raise ArithmeticError("No balanced assignment")
        while vacant is not None:
            current = predecessor[vacant]
            seat[vacant] = current
            vacant = incoming[current]
    return {triples[item]: hosts[slot] for slot, item in enumerate(seat) if item < len(triples)}


def order_segments(k, modules):
    segments = [[] for _ in range(k)]
    alphabet = 0
    for vertices, words in modules:
        for vertex, word in zip(vertices, words, strict=True):
            others = [u for u in vertices if u != vertex]
            key = (vertex-others[0])*(vertex-others[1])
            segments[vertex].append((key, tuple(sorted(vertices)), [a+alphabet for a in word]))
        alphabet += 1 + max(a for w in words for a in w)
    return [[v for _, _, word in sorted(row) for v in word] for row in segments], alphabet


def extend(words, used, m, q, n):
    """Fill degree slots, pair opposite positions on a list, then truncate."""
    spare = q-used
    degrees = [max(0, (n-len(word)+m-1)//m) for word in words]
    unused = 2*spare-sum(degrees)
    if spare < 0 or unused < 0 or max(degrees) > spare:
        raise ValueError("The requested common length exceeds this core's edge budget")
    for i, need in enumerate(degrees):
        add = min(spare-need, unused)
        degrees[i] += add
        unused -= add
    assert unused == 0
    stubs = [i for i, count in enumerate(degrees) for _ in range(count)]
    prefixes = [[] for _ in words]
    tails = [[] for _ in words]
    for label, (u, v) in enumerate(zip(stubs[:spare],stubs[spare:],strict=True),used):
        assert u < v
        prefixes[u] += [label]*m
        tails[v] += [label]*m
    return [(prefix+word+tail[::-1])[:n] for prefix,word,tail in zip(prefixes,words,tails,strict=True)]


def construct(m, k, q):
    if m < 2 or k < 4:
        raise ValueError("Requires m>=2 and k>=4")
    triples = list(combinations(range(k),3))
    c = len(triples)
    total = 2*m*q + m*m*c
    n, remainder = divmod(total, k)
    target = [n+remainder]+[n]*(k-1)
    switches = {}
    transfer = 0
    for i, length in enumerate(target[:-1]):
        transfer = (transfer+length) % m
        if transfer:
            vertices = (i,i+1,(i+2)%k)
            switches[tuple(sorted(vertices))] = (vertices,transfer)
    untouched = [triple for triple in triples if triple not in switches]
    short = balanced_roles(k, untouched)
    modules = []
    for triple in triples:
        if triple in switches:
            vertices, transfer = switches[triple]
        else:
            s = short[triple]
            vertices = (*sorted(set(triple)-{s}),s)
            transfer = 0
        modules.append((vertices,block_words(m,transfer)))
    rows, used = order_segments(k,modules)
    a = [len(w) for w in rows]
    assert sum(a) == 2*m*used+m*m*c
    assert all((t-v)%m == 0 for t,v in zip(target,a))
    words = extend(rows,used,m,q,n)
    return dict(m=m,k=k,q=q,n=n,core_letters=used,switches=len(switches),core_lengths=a,words=words)


def k4_seed(q):
    """Smaller threshold: two explicit residue classes for k=4, m=4."""
    if q < 28 or q == 29:
        raise ValueError("This constructor starts at q=28 even and q=31 odd")
    roles = [(0,1,2),(0,3,1),(2,3,0),(1,2,3)]
    modules = [(vertices,block_words(4,2 if q%2 and j in (0,2) else 0))
               for j,vertices in enumerate(roles)]
    rows, used = order_segments(4,modules)
    n = 2*q+16
    words = extend(rows,used,4,q,n)
    return dict(m=4,k=4,q=q,n=n,core_letters=used,words=words)


def lcs(u, v):
    positions = {}
    for i, letter in enumerate(u):
        positions[letter] = positions.get(letter,0) | 1<<i
    state = 0
    for letter in v:
        x = state|positions.get(letter,0)
        state = x & ~(x-((state<<1)|1))
    return state.bit_count()


def verify(case):
    m,k,q,n,words = (case[field] for field in ("m","k","q","n","words"))
    assert n>m and len(words)==k and n==(2*m*q + m*m*comb(k,3))//k
    assert all(len(w)==n and min(w)>=0 and max(w)<q and max(Counter(w).values())<=m for w in words)
    assert all(lcs(u,v)<=m for u,v in combinations(words,2))


def self_check():
    local = 0
    for m in range(2,13):
        for transfer in range(m):
            w = block_words(m,transfer)
            assert all(lcs(a,b) == m for a,b in combinations(w,2))
            assert sum(map(len,w)) == 2*m*(2*m-1+bool(transfer)) + m*m
            assert all(max(Counter(row).values())<=m for row in w)
            local += 1
    cases = Counter()
    for m,max_k in ((2,7),(3,7),(4,12),(5,7),(6,7)):
        for k in range(4,max_k+1):
            threshold = (2*m-1)*comb(k,3)+(3 if m==4 else m+2)*k
            for q in range(threshold,threshold+2*k):
                verify(construct(m,k,q))
                cases[m] += 1
    small = [28,*range(30,56)]
    for q in small:
        verify(k4_seed(q))
    return dict(local_modules=local, full_cases=dict(sorted(cases.items())),
                k4_special_cases=len(small), k4_checked_q=small,
                checker="independent bitset LCS, implicit constant words")


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("Assertions must remain enabled")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("parameters", nargs="*", type=int, metavar="INT")
    parser.add_argument("--k4-seed",action="store_true")
    args = parser.parse_args()
    if args.k4_seed and len(args.parameters)==1:
        case=k4_seed(*args.parameters)
    elif not args.k4_seed and len(args.parameters)==3:
        case=construct(*args.parameters)
    elif not args.parameters and not args.k4_seed:
        print(json.dumps(self_check(),indent=2))
        raise SystemExit
    else:
        parser.error("provide m k q, or --k4-seed q, or no parameters for self-check")
    verify(case)
    print(json.dumps(case))

