"""Exact disjoint packing of complete rank-mask catalogues. SAT is local feasibility only."""
import argparse
import itertools
import json
from collections import Counter,defaultdict
from functools import lru_cache
from pathlib import Path

PAIRS=((0,1),(0,2),(1,2))
FULL=2**64-1


def bits(mask):
    while mask:
        low=mask&-mask
        yield low.bit_length()-1
        mask-=low


def cost(c):
    a,b,d=sorted(c)
    if not a:
        return 0
    return a*b if sum(c)>8 else b+2*a-2


def profile(s):
    cs=tuple(tuple(map(int,x)) for x in s.split())
    if not cs or any(len(x)!=3 or max(x)>4 for x in cs):
        raise ValueError("invalid profile")
    return cs


def actual(col,ms):
    if not min(col):
        assert not ms
        return 0
    result=0
    for s,(u,v) in zip(ms,PAIRS,strict=True):
        assert len(s)==col[u]*col[v] and set(s)<=set("1234")
        for i,j in itertools.product(range(col[u]),range(col[v])):
            t=i*col[v]+j
            assert (not i or s[t-col[v]]<=s[t]) and (not j or s[t-1]<=s[t])
            assert not (i and j) or s[t-col[v]-1]<s[t]
    for pos in itertools.product(*map(range,col)):
        x,y,z=[int(s[pos[u]*col[v]+pos[v]])-1 for s,(u,v) in zip(ms,PAIRS)]
        result|=1<<(16*x+4*y+z)
    return result


def load_shards(paths,kind,extra):
    reps={}
    seen=set()
    part_count=None
    for path in paths:
        d=json.loads(path.read_text(encoding="ascii"))
        part,parts=d["part"],d["parts"]
        if part_count is None:
            part_count=parts
        assert d["type"]==kind and d["extra"]==extra and parts==part_count
        assert 0<=part<parts and part not in seen
        seen.add(part)
        a,b,c=d["matrix_counts"]
        assert d["pairs"]==len(range(part,a,parts))*b
        assert d["third_tested"]==(d["pairs"]-d["pruned"])*c
        counts=Counter()
        last=-1
        col=tuple(map(int,kind))
        assert d["cap"]==cost(col)+extra and d["lower"]==cost(col)
        with path.with_suffix("").open(encoding="ascii") as f:
            for line in f:
                word,*ms=line.split()
                mask=int(word,16)
                assert mask>last and actual(col,ms)==mask
                last=mask
                size=mask.bit_count()
                assert cost(col)<=size<=d["cap"]
                counts[size]+=1
                reps.setdefault(mask,tuple(ms))
        assert sum(counts.values())==d["masks"]
        assert [counts[i] for i in range(d["cap"]+1)]==[row[1] for row in d["by_size"]]
    if part_count is None or len(seen)!=part_count:
        raise ValueError(f"missing catalog shards for {kind}")
    return reps


def reorient(col,ms):
    # canon_to_input maps the canonical nonincreasing-frequency row order into the input.
    canon_to_input=sorted(range(3),key=lambda i:(-col[i],i))
    base=tuple(col[i] for i in canon_to_input)
    ans=[]
    for i,j in PAIRS:
        u,v=canon_to_input.index(i),canon_to_input.index(j)
        s=ms[PAIRS.index(tuple(sorted((u,v))))]
        if u>v:
            s="".join(s[b*base[u]+a] for a in range(base[u]) for b in range(base[v]))
        ans.append(s)
    return tuple(ans)


@lru_cache(None)
def oriented_bytes(col):
    perm=sorted(range(3),key=lambda i:(-col[i],i))
    axes=[PAIRS.index(tuple(sorted((perm.index(i),perm.index(j))))) for i,j in PAIRS]
    vectors=[]
    for byte in range(8):
        table=[0]*256
        for x in range(1,256):
            bit=x&-x
            t=8*byte+bit.bit_length()-1
            coords=(t//16,(t//4)%4,t%4)
            j=16*coords[axes[0]]+4*coords[axes[1]]+coords[axes[2]]
            table[x]=table[x^bit]|(1<<j)
        vectors.append(table)
    return vectors


class Domain:
    def __init__(self,col,raw,slack):
        lower=cost(col)
        self.w={}
        lut=oriented_bytes(col)
        for mask,ms in raw.items():
            if mask.bit_count()>lower+slack:
                continue
            # Any certified proper submask may replace this letter without affecting others.
            if mask.bit_count()>lower and any((mask^(1<<b)) in raw for b in bits(mask)):
                continue
            oriented=sum(lut[j][(mask>>(8*j))&255] for j in range(8))
            self.w[oriented]=ms
        self.masks=sorted(self.w)
        n=(len(self.masks)+7)//8
        cells=[bytearray(n) for _ in range(64)]
        sizes=[bytearray(n) for _ in range(slack+1)]
        for i,m in enumerate(self.masks):
            byte,shift=divmod(i,8)
            for z in bits(m):
                cells[z][byte]|=1<<shift
            sizes[m.bit_count()-lower][byte]|=1<<shift
        self.cell=[int.from_bytes(x,"little") for x in cells]
        self.caps=[]
        cap=0
        for x in sizes:
            cap|=int.from_bytes(x,"little")
            self.caps.append(cap)

    @lru_cache(maxsize=8192)
    def blocks(self,mask):
        res=0
        for z in bits(mask):
            res|=self.cell[z]
        return res


def solve(cols,domains,budget):
    nodes=0
    assignment={}
    def visit(live,taken):
        nonlocal nodes
        if budget and nodes>=budget:
            return "UNKNOWN"
        nodes+=1
        if not live:
            return "SAT"
        slack=64-taken.bit_count()-sum(cost(cols[i]) for i in live)
        if slack<0:
            return "UNSAT"
        live={i:x&domains[i].caps[slack] for i,x in live.items()}
        key=min(live,key=lambda i:live[i].bit_count())
        count=live[key].bit_count()
        if not count:
            return "UNSAT"
        pivot=None
        holes=0
        for z in bits(FULL^taken):
            n=int(slack>0)
            for i,x in live.items():
                n+=(x&domains[i].cell[z]).bit_count()
                if n>=count and n>1:
                    break
            if n==int(slack>0):
                holes|=1<<z
            if n<count:
                pivot,count=z,n
        if holes:
            if holes.bit_count()>slack:
                return "UNSAT"
            return visit(live,taken|holes)
        def put(i,j):
            m=domains[i].masks[j]
            assert not taken&m
            rest={k:x&~domains[k].blocks(m) for k,x in live.items() if k!=i}
            status=visit(rest,taken|m)
            if status=="SAT":
                assignment[i]=m
            return status
        if pivot is None:
            choices=((key,j) for j in bits(live[key]))
        else:
            choices=((i,j) for i,x in live.items() for j in bits(x&domains[i].cell[pivot]))
        for i,j in choices:
            status=put(i,j)
            if status!="UNSAT":
                return status
        if pivot is not None and slack:
            bit=1<<pivot
            rest={k:x&~domains[k].cell[pivot] for k,x in live.items()}
            return visit(rest,taken|bit)
        return "UNSAT"
    live={i:d.caps[-1] for i,d in domains.items()}
    status=visit(live,0)
    result=dict(status=status,nodes=nodes)
    if status=="SAT":
        union=0
        output=[]
        for i,c in enumerate(cols):
            m=assignment.get(i,0)
            ms=reorient(c,domains[i].w[m]) if i in domains else ()
            assert actual(c,ms)==m and not union&m
            union|=m
            output.append(dict(mask=f"{m:016x}",matrices=ms))
        result["packing"]=output
    return result


def main():
    p=argparse.ArgumentParser(description=__doc__)
    source=p.add_mutually_exclusive_group(required=True)
    source.add_argument("--profile")
    source.add_argument("--profiles",type=Path)
    p.add_argument("--catalog-dir",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--slack-max",type=int,default=1)
    p.add_argument("--nodes",type=int,default=250000)
    p.add_argument("--part",type=int,default=0)
    p.add_argument("--parts",type=int,default=1)
    p.add_argument("--rank-reference",type=Path,
                   help="prior verified ranks-TYPE.stdout directory; compare minima and total tuple counts")
    args=p.parse_args()
    if min(args.slack_max,args.nodes)<0 or not 0<=args.part<args.parts:
        p.error("bad limits")
    files=defaultdict(list)
    for path in args.catalog_dir.glob("*.tsv.json"):
        d=json.loads(path.read_text(encoding="ascii"))
        files[d["type"],d["extra"],d["parts"]].append(path)
    @lru_cache(None)
    def read_group(kind,e,n):
        paths=files[kind,e,n]
        reps=load_shards(paths,kind,e)
        ref=args.rank_reference/f"ranks-{kind}.stdout" if args.rank_reference else None
        if ref and ref.exists():
            prior=json.loads(ref.read_text(encoding="utf8"))
            meta=[json.loads(x.read_text(encoding="ascii")) for x in paths]
            lo=meta[0]["lower"]
            assert prior["type"]==kind and prior["minimum"]==lo
            assert prior["minimizers"]==sum(x["by_size"][lo][0] for x in meta)
            assert prior["triples"]==sum(x["pairs"]*x["matrix_counts"][2] for x in meta)
        return reps
    @lru_cache(None)
    def raw(kind,extra):
        opts=sorted((e,n) for k,e,n in files if k==kind and e>=extra and len(files[k,e,n])==n)
        if not opts:
            raise ValueError(f"need complete catalogue of {kind} with extra >= {extra}")
        e,n=opts[0]
        return read_group(kind,e,n)
    @lru_cache(None)
    def domain(c,s):
        kind="".join(map(str,sorted(c,reverse=True)))
        return Domain(c,raw(kind,s),s)
    lines=[args.profile] if args.profile else args.profiles.read_text(encoding="ascii").splitlines()
    counts=Counter()
    with args.out.open("w",encoding="utf8") as out:
        for row,line in enumerate(lines):
            if row%args.parts!=args.part:
                continue
            c=profile(line)
            s=64-sum(map(cost,c))
            if s<0:
                result=dict(status="UNSAT",reason="rank-bound",nodes=0)
            elif s>args.slack_max:
                result=dict(status="SKIPPED",reason="slack-limit",nodes=0)
            else:
                domains={i:domain(x,s) for i,x in enumerate(c) if min(x)}
                result=solve(c,domains,args.nodes)
            counts[result["status"]]+=1
            print(json.dumps(dict(row=row,profile=line,slack=s,**result),separators=(",",":")),
                  file=out,flush=True)
    print(json.dumps(dict(part=args.part,parts=args.parts,results=counts)))


if __name__=="__main__":
    main()
