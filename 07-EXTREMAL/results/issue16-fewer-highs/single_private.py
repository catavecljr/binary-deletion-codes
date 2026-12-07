"""Certify impossible oriented private deficits before joining the four faces."""
from collections import Counter
from functools import lru_cache
from hashlib import sha256
from itertools import permutations
from pathlib import Path
from zipfile import ZipFile
import json
import os
import sys

import row_budgets as b
from match import Target

here=Path(__file__).resolve().parent
out=Path("evidence")
P=tuple(permutations(range(3)))
def key(pub,e,ell,d):
    c,=pub
    x,y=min((tuple(c[i] for i in p),tuple(d[i] for i in p)) for p in P)
    return e,4*ell-b.rank(c),x,y

def checked(name,expected,head,member):
    path=here/name
    assert sha256(path.read_bytes()).hexdigest()==expected
    with ZipFile(path) as z:
        assert z.read("head.txt").decode().strip()==head
        for line in z.read("SHA256SUMS").decode().splitlines():
            d,n=line.split(maxsplit=1)
            assert sha256(z.read(n.removeprefix("./"))).hexdigest()==d
        return json.loads(z.read(member))

def work(index):
    rows=b.inputs(1)
    prev=checked("price-summary.zip","8e9025c165adc16fe18f57991e02dd5b7ab2af297ad4c0aa11c29fe1a204a152",
                 "bb1f96564b0352a37cafe36be391877d861c352d","coverage.json")["results"]["1"]
    assert prev["checked"]==len(rows) and len(prev["retained"])==19
    if index is None:return sorted(map(int,prev["retained"]))
    assert str(index) in prev["retained"]
    row=rows[index]
    high=tuple(map(tuple,row["high"]))
    pubs=tuple(tuple(sorted(x)) for x in zip(*(b.projections(c) for c in high)))
    wanted=set()
    for cap in row["capacities"]:
        for p,ell,es in zip(pubs,cap["ell"],cap["private_sizes"]):
            for e in es:
                wanted.update(key(p,e,ell,d) for d in b.menu(p,e,ell))
    return high,row["capacities"],sorted(wanted)

def bans():
    catalog=checked("six-tail-source.zip","614433be79c44e9b7cf52e455fcb69c2ad39c5f2d9cc8c2a10c2935d8951f8ca",
                    "44eb3a952e0328e41b659280d357043c4c347010","cores.json")
    small=[tuple(tuple(map(int,c)) for c in r["profile"].split()) for r in catalog if len(r["profile"].split()[0])==3]
    oriented={tuple(sorted(tuple(c[i] for i in p) for c in row)) for row in small for p in P}
    return small,sorted(oriented,key=lambda x:(len(x),x))

def encode(c):return "".join(map(str,c))
def prepare(index):
    high,capacity,queries=work(index)
    _,cuts=bans()
    with (out/"cuts.txt").open("w") as f:
        for row in cuts:f.write(str(len(row))+" "+" ".join(map(encode,row))+"\n")
    with (out/"queries.txt").open("w") as f:
        for i,(e,fee,c,d) in enumerate(queries):print(i,e,fee,encode(c),*d,file=f)
    print(json.dumps(dict(index=index,high=high,queries=len(queries),oriented_cuts=len(cuts))))

def finish(index):
    high,capacity,queries=work(index)
    small,_=bans()
    tested={}
    histogram=Counter()
    for line in (out/"search.stdout").read_text().splitlines():
        words=line.split()
        i=int(words[0]);status=words[1];nodes=int(words[2])
        e,fee,c,d=queries[i]
        assert i==len(tested) and status in {"COUNTS","OPEN","EXCLUDED"}
        assert nodes==30001 if status=="OPEN" else 0<nodes<=30000
        if status=="COUNTS":
            seq=[tuple(map(int,w)) for w in words[3:]]
            assert len(seq)==e+1 and seq[0]==c and tuple(sum(4-x[j] for x in seq[1:]) for j in range(3))==d
            assert sum(b.rank(x)-4*(sum(x)-8) for x in seq[1:])<=fee
            assert all(sum(max(0,sum(x)-8-j) for x in seq)<=(4-j)**2 for j in range(4)) and sum(sum(x)>=11 for x in seq)<=3
            # An independent implementation of bipartite matching checks the witness.
            t=Target(tuple(seq))
            assert not any(t.embedding(cut) for cut in small)
        else:assert len(words)==3
        tested[queries[i]]=status;histogram[status]+=1
    assert len(tested)==len(queries)
    old=b.menu
    @lru_cache(None)
    def filtered(p,e,ell):return tuple(d for d in old(p,e,ell) if tested[key(p,e,ell,d)]!="EXCLUDED")
    b.menu=filtered
    example=b.first(high,capacity)
    result=dict(index=index,high=high,head=os.environ["GITHUB_SHA"],local=histogram,example=example)
    (out/"result.json").write_text(json.dumps(result)+"\n")
    print(json.dumps(result))

if __name__=="__main__":
    if sys.argv[1]=="plan":print(json.dumps(work(None)))
    elif sys.argv[1]=="prepare":prepare(int(sys.argv[2]))
    else:
        assert sys.argv[1]=="finish"
        finish(int(sys.argv[2]))
