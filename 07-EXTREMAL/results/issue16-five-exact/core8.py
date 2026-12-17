"""Verify supplied maps directly, independently recount by subset DP, replay on fresh bytes."""
from itertools import permutations
from pathlib import Path
from zipfile import ZipFile
import json
from formula8 import columns, generate, pattern
from proofs import digest, out, verify

def parse(line):
    return [tuple(map(int,c)) for c in line.split()]

def admissible(tab,perm,idx):
    return (sorted(perm)==[0,1,2,3] and len(idx)==len(set(idx))==8 and min(idx)>=0 and max(idx)<14
            and all(tab[idx[j]][perm[i]]>=columns[j][i] for i in range(4) for j in range(8)))

def count_maps(seq):
    # During the search the state is a set of used table columns. Merging
    # paths with equal state preserves all choices for the next pattern column.
    orders=list(permutations(range(4)))
    masks={}
    for i,line in enumerate(seq):
        tab=parse(line)
        eligible=[sum((v>=k)<<j for j,c in enumerate(tab) for v in [c[r]])
                  for r in range(4) for k in range(5)]
        for perm in orders:
            req=masks.get(perm)
            if req is None:
                req=[tuple(5*perm[r]+c[r] for r in range(4)) for c in columns]
                masks[perm]=req
            sets=[eligible[a]&eligible[b]&eligible[c]&eligible[d] for a,b,c,d in req]
            if 0 in sets:continue
            states={0:()}
            priority=sorted(range(8),key=lambda j:sets[j].bit_count())
            for j in priority:
                following={}
                for taken,path in states.items():
                    available=sets[j]&~taken
                    while available:
                        bit=available&-available
                        available^=bit
                        following.setdefault(taken|bit,path+(bit.bit_length()-1,))
                states=following
                if not states:break
            if states:
                target=dict(zip(priority,next(iter(states.values()))))
                idx=[target[j] for j in range(8)]
                assert admissible(tab,perm,idx)
                yield i,[list(perm),idx]
                break

def extract():
    file=Path("source.zip")
    assert digest(file.read_bytes())=="9dbc9b7349474cb5ccdbc6b1d022d91c3165431f039246ff1b21d4ff1c9d0cab"
    with ZipFile(file) as z:
        for line in z.read("SHA256SUMS.txt").decode().splitlines():
            h,n=line.split(maxsplit=1)
            assert digest(z.read(n))==h
        assert z.read("kernel.txt").decode().strip()==pattern
        assert digest(z.read("results.zip"))=="76c1d36eb3c286d2431d7d8c3cca0280dc1a59481831dc9ca87b873558ee21d9"
        rebuilt=generate()
        assert rebuilt.startswith(b"p cnf 1864 81439\n") and rebuilt==z.read("order.cnf")
        raw=z.read("order.drat")
        print("CNF",digest(rebuilt),"DRAT",digest(raw))
        verify("core",rebuilt,raw)
        supplied=json.loads(z.read("injections.json"))
    seq=Path("prep/tables.txt").read_text().splitlines()
    assert len(seq)==19480 and len(supplied)==1237
    for key,(perm,idx) in supplied.items():
        i=int(key)
        assert str(i)==key and 0<=i<len(seq) and admissible(parse(seq[i]),perm,idx)
    independent=dict(count_maps(seq))
    assert set(independent)==set(map(int,supplied))
    for i in (16992,16993):
        assert admissible(parse(seq[i]),[0,1,2,3],[2,3,6,7,8,9,10,11])
    (out/"maps.json").write_text(json.dumps(independent)+"\n")
    (out/"core.cnf").write_bytes(rebuilt)
    (out/"core.drat").write_bytes(raw)
    print("supplied witnesses valid; identical sets of",len(independent),"tables")

if __name__=="__main__":extract()
