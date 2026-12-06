"""Independent small catalogue and exact-cover regression checks; no external solver."""
import argparse
import itertools
import json
import subprocess
import tempfile
from collections import defaultdict
from pathlib import Path

from pack_catalog import Domain, PAIRS, actual, cost, load_shards, reorient, solve


def all_matrices(n,m):
    for seq in itertools.product("1234",repeat=n*m):
        if all((not i or seq[i*m+j]>=seq[(i-1)*m+j]) and
               (not j or seq[i*m+j]>=seq[i*m+j-1]) and
               (not (i and j) or seq[i*m+j]>seq[(i-1)*m+j-1])
               for i,j in itertools.product(range(n),range(m))):
            yield "".join(seq)


def lcs(a,b):
    r=[0]*(len(b)+1)
    for x in a:
        last,r=r,[0]
        for j,y in enumerate(b):
            r.append(last[j]+1 if x==y else max(last[j+1],r[-1]))
    return r[-1]


def exercise_packing(words):
    raw=defaultdict(dict)
    cols=[]
    for label in "1234567":
        pos=[[i for i,x in enumerate(w) if x==label] for w in words]
        c=tuple(map(len,pos))
        cols.append(c)
        perm=sorted(range(3),key=lambda i:(-c[i],i))
        base=tuple(c[i] for i in perm)
        ms=tuple("".join(str(1+lcs(words[perm[i]][:u],words[perm[j]][:v]))
                         for u in pos[perm[i]] for v in pos[perm[j]]) for i,j in PAIRS)
        mask=actual(base,ms)
        raw[base][mask]=ms
    slack=64-sum(map(cost,cols))
    assert slack in (0,1)
    domains={i:Domain(c,raw[tuple(sorted(c,reverse=True))],slack) for i,c in enumerate(cols)}
    for i,d in domains.items():
        assert all(actual(cols[i],reorient(cols[i],d.w[m]))==m for m in d.masks)
    def brute(ds):
        for picks in itertools.product(*(d.masks for d in ds.values())):
            if all(not x&y for x,y in itertools.combinations(picks,2)):
                return True
        return False
    assert solve(cols,domains,0)["status"]=="SAT" and brute(domains)
    for d in domains.values():
        for j in range(len(d.caps)):
            d.caps[j]&=1
        d.masks=d.masks[:1]
    assert (solve(cols,domains,0)["status"]=="SAT")==brute(domains)
    return slack


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--generator",required=True,type=Path)
    args=p.parse_args()
    with tempfile.TemporaryDirectory() as tmp:
        meta=[]
        for part in range(2):
            path=Path(tmp)/f"211-{part}.tsv"
            subprocess.run([str(args.generator.resolve()),"211","1",str(path),str(part),"2"],
                           check=True,stdout=subprocess.DEVNULL)
            meta.append(Path(str(path)+".json"))
        raw=load_shards(meta,"211",1)
        expected=set()
        c=(2,1,1)
        for ms in itertools.product(*(all_matrices(c[i],c[j]) for i,j in PAIRS)):
            m=actual(c,ms)
            if m.bit_count()<=2:
                expected.add(m)
        assert expected==raw.keys()
    a="".join(str(i)*4 for i in range(1,8))
    b=a[::-1]
    w="".join(str(4+i-j) for i in range(4) for j in range(4))
    slacks=[exercise_packing((x,b,w)) for x in (a,a[1:])]
    print(json.dumps(dict(exhaustive_masks=len(expected),full_grid_slacks=slacks)))


if __name__=="__main__":
    main()
