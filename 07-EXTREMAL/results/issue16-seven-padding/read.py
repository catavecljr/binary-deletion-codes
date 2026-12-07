"""Verify each deleted-alphabet and boundary-padding certificate by explicit slot assignment."""
import csv
from collections import Counter
from hashlib import file_digest
import json
import os
from pathlib import Path
import shutil
import sys
from zipfile import ZipFile

out=Path("evidence")
limits={3:{3:11,4:14,5:16,6:20,7:22,8:26,9:29,10:31},4:{4:12,5:15,6:18,7:21,8:24,9:27}}
def digest(p):
    with p.open("rb") as f:return file_digest(f,"sha256").hexdigest()

def source():
    p=Path("source.zip")
    assert digest(p)=="792c0b1b89b2303ede625c7d4c98030984c5e36d3e49bb4a2fa4e48f485c1257"
    with ZipFile(p) as z:
        assert z.read("head.txt").strip()==b"f1cedd1a5ae236820d8fe928e06b39816d64cd31" and int(z.read("enumerate.exit.txt"))==0
        assert b"final_orbits=6822584" in z.read("enumerate.stderr")
        dest=Path("tables.txt")
        with z.open("enumerate.stdout") as i,dest.open("wb") as o:shutil.copyfileobj(i,o)
    assert digest(dest)=="f84a66101bcc9f51b1ddfbe1d947de772eeecdf77d77fecf26fcfd62f52503ee"

def verify():
    decisions=Counter();by_high=Counter();cert=out/"witnesses.bin"
    assert cert.stat().st_size==2*6822584
    with cert.open("rb") as answers,Path("tables.txt").open("rb") as tables:
        for line in tables:
            mask,kind=answers.read(2)
            tokens=line.split()
            assert len(tokens)==7
            high=sum(48 not in v for v in tokens)
            by_high[high,bool(mask)]+=1
            if not mask:
                assert kind==0
                continue
            k,q=divmod(kind,16);assert 0<mask<128 and q in limits[k]
            cols=[a for j,a in enumerate(tokens) if mask>>j&1]
            lens=[sum(x)-48*len(cols) for x in zip(*cols)]
            rows=sorted(range(4),key=lambda i:-lens[i])[:k]
            goal=limits[k][q]+1;e=q-len(cols);assert e>=0
            remaining=[goal-lens[i] for i in rows]
            slots=[[] for _ in range(e)];ptr=0
            for i,gap in zip(rows,remaining):
                for t in range(0,gap,4):
                    assert e
                    slots[ptr%e].append(i);ptr+=1
            assert all(len(v)<=2 and len(set(v))==len(v) for v in slots)
            assert all(lens[i]+4*sum(i in v for v in slots)>=goal for i in rows)
            decisions[k,q,len(cols)]+=1
        assert not answers.read(1)
    with (out/"sieve.stdout").open() as f:entries=list(csv.DictReader(f))
    assert sum(v for v in by_high.values())==6822584 and len(entries)==8
    for r in entries:
        h=int(r["high"])
        assert (by_high[h,True],by_high[h,False])==(int(r["excluded"]),int(r["remaining"]))
        assert int(r["input"])==by_high[h,True]+by_high[h,False]
    result=dict(head=os.environ["GITHUB_SHA"],total=6822584,excluded=sum(decisions.values()),reasons={str(k):v for k,v in sorted(decisions.items())},strata=entries,proof_sha256=digest(cert))
    (out/"result.json").write_text(json.dumps(result)+"\n");print(json.dumps(result))

if __name__=="__main__":
    if sys.argv[1]=="source":source()
    else:
        assert sys.argv[1]=="verify"
        verify()
