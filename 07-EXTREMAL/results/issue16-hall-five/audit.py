"""Check the five-column orbit census, then use the established face and tail enumeration."""
from collections import Counter
from hashlib import sha256
from itertools import combinations, permutations
import json
import math
import os
from pathlib import Path
import sys
from types import SimpleNamespace

out = Path("evidence")
results = Path(__file__).resolve().parents[1]
old = results / "issue16-four-remaining"
sys.path.insert(0, str(old))
import few_high

def deficiency(cols):
    neighbors = [{i for i,c in enumerate(cols) if c[r]==1} for r in range(4)]
    for k in range(1,5):
        for rows in combinations(range(4),k):
            n = set().union(*(neighbors[r] for r in rows))
            if len(n)<k:
                assert len(n)==k-1
                assert all(sum(j in neighbors[r] for r in rows)>=2 for j in n)
                for i,j in combinations(rows,2):
                    assert sum(min(c[i],c[j]) for c in cols)>=11-k
                return k
    raise AssertionError("four distinct singletons")

def orbits():
    def cycles(n):
        hist=Counter()
        for p in permutations(range(n)):
            used=set()
            sizes=[]
            for i in range(n):
                if i in used:continue
                start=len(used)
                while i not in used:
                    used.add(i)
                    i=p[i]
                sizes.append(len(used)-start)
            hist[tuple(sorted(sizes))]+=1
        return hist
    s=sum(v*w*4**sum(math.gcd(i,j) for i in x for j in y)
          for x,v in cycles(4).items() for y,w in cycles(5).items())
    assert s%2880==0
    return s//2880

def census(p):
    rows=[list(map(int,x.split())) for x in (p/"caps.stderr").read_text().splitlines()]
    assert len(rows)==5 and all(len(r)==30 and r[0]==i for i,r in enumerate(rows))
    assert all(sum(r[9:])==r[6] for r in rows[1:])
    return rows

def norm(lines):
    return "".join(line+"\n" for line in sorted(lines)).encode()

def shard(i):
    counts=census(out)
    index=Counter()
    unique=set()
    for high,fs,room in few_high.read_sizes(out/"caps.stdout",5):
        assert len(high)==5 and all(len(c)==4 and 1<=min(c)<=max(c)<=4 for c in high)
        assert sum(map(sum,high))>=57 and sum(fs)<=9 and min(fs)>=0 and room>=0
        assert (high,fs) not in unique
        unique.add((high,fs))
        index[deficiency(high)]+=1
    assert all(index[k]==counts[k][7] for k in range(1,5))
    (out/"census.json").write_text(json.dumps(dict(shard=i,stats=counts,sizes=index))+"\n")
    print(json.dumps(dict(shard=i,sizes=index)))

def collect(parts):
    ids=set()
    totals=[[0]*29 for _ in range(5)]
    stages={}
    tables=set()
    for path in sorted(Path("parts").glob("*/census.json")):
        p=path.parent
        a=json.loads(path.read_bytes())
        i=a["shard"]
        assert i not in ids and (p/"head.txt").read_text().strip()==os.environ["GITHUB_SHA"]
        ids.add(i)
        for stage in ("compile","caps","check","lengths","rigid","spectra"):
            assert int((p/(stage+".exit.txt")).read_bytes())==0
        rows=census(p)
        assert a["stats"]==rows
        for k,r in enumerate(rows):
            for j,val in enumerate(r[1:]):totals[k][j]+=val
        prev=sum(r[7] for r in rows[1:])
        for stage in ("lengths","rigid","spectra"):
            rec=json.loads((p/(stage+".json")).read_bytes())
            assert rec["counts"].get("sizes",0)==prev
            lines=(p/(stage+".txt")).read_text().splitlines()
            prev=rec["surviving_sizes"]
            assert len(lines)==prev
            stages.setdefault(stage,Counter()).update(deficiency([tuple(map(int,c)) for c in line.split()[:5]]) for line in lines)
        raw=(p/"tables.txt").read_text().splitlines()
        assert len(raw)==len(set(raw))==rec["tables"] and not tables.intersection(raw)
        tables.update(raw)
    assert ids==set(range(parts)) and totals[0][0]==orbits()==400709367
    final=Counter()
    for line in tables:
        cols=[tuple(map(int,c)) for c in line.split()]
        assert len(cols)==14 and all(len(c)==4 and min(c)>=0 and max(c)<=4 for c in cols)
        high=[c for c in cols if min(c)]
        assert len(high)==5 and list(map(sum,zip(*cols)))==[40]*4
        final[deficiency(high)]+=1
    (out/"tables.txt").write_bytes(norm(tables))
    result=dict(head=os.environ["GITHUB_SHA"],shards=parts,orbits=totals[0][0],mass57=totals[0][1],
                by_defect={k:dict(zip(("hall","pair","projection","binary","face","viable","sizes"),totals[k][:7])) for k in range(1,5)},
                min_pair={k:totals[k][8:] for k in range(1,5)},stages=stages,open_by_defect=final,
                tables=len(tables),sha256=sha256(norm(tables)).hexdigest())
    (out/"summary.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result))

if __name__=="__main__":
    mode,arg=sys.argv[1:]
    if mode=="check":shard(int(arg))
    elif mode=="collect":collect(int(arg))
    else:
        assert mode in ("lengths","rigid","spectra")
        few_high.run(SimpleNamespace(q=14,h=5,mode=mode,length=None,results=results,helpers=None,
            cores=old/"extension-cores.txt",sizes=out/arg,out=out/(mode+".txt"),report=out/(mode+".json"),
            tables=out/"tables.txt" if mode=="spectra" else None))
