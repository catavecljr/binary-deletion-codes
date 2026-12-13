"""All one-universal-letter orbits for four 39-position words on 14 letters."""
from collections import Counter
from hashlib import sha256
from itertools import combinations,combinations_with_replacement
import json
from pathlib import Path
import subprocess
import sys

here=Path(__file__).resolve().parent
res=here.parent
sys.path.insert(0,str(res/"issue16-four-remaining"))
import few_high as few
sys.path.insert(0,str(res/"issue16-four-high-open"))
from cap_verify import lcs_dp,lcs_positions

types=list(combinations_with_replacement(range(1,5),4))
out=Path("evidence")

def shape_inputs():
    inputs={t:[] for t in types}
    stats=Counter()
    for high,fs,room in few.small_sizes(14,39,1,stats):
        t,=high
        inputs[t].append(few.line_of(high,fs,room))
    assert len(types)==stats["orbits"]==35
    return inputs

def project(i):
    t=types[i];rows=shape_inputs()[t]
    (out/"sizes.txt").write_text("".join(x+"\n" for x in rows))
    args=[sys.executable,"-B",str(res/"issue16-four-remaining/few_high.py"),str(res),str(res/"issue16-four-remaining/extension-cores.txt"),"14","1","rigid",str(out/"kept.txt"),str(out/"rigid.json"),"--sizes",str(out/"sizes.txt"),"--length","39"]
    (out/"rigid.command.json").write_text(json.dumps(args)+"\n")
    with (out/"rigid.stdout").open("wb") as s,(out/"rigid.stderr").open("wb") as e:
        r=subprocess.run(args,stdout=s,stderr=e)
    (out/"rigid.exit.txt").write_text(str(r.returncode)+"\n")
    r.check_returncode()
    kept=(out/"kept.txt").read_text().splitlines()
    assert len(set(kept))==len(kept) and set(kept)<=set(rows)
    (out/"result.json").write_text(json.dumps(dict(index=i,high=t,sizes=len(rows),surviving=kept))+"\n")

def replace_weak():
    source=res/"issue16-four-remaining/cross-witnesses.jsonl"
    row,=[r for r in map(json.loads,source.read_bytes().splitlines()) if r["q"]==14 and len(r["words"][0])==39]
    words=row["words"]
    assert set.intersection(*map(set,words))=={0,1}
    tried=valid=0;examples=[]
    for i,old in enumerate(words):
        for high in (0,1):
            if old.count(high)!=1:continue
            base=[x for x in old if x!=high];seen=set()
            for x in range(14):
                if x==high or base.count(x)>=4:continue
                for j in range(39):
                    w=tuple(base[:j]+[x]+base[j:])
                    if w in seen:continue
                    seen.add(w)
                    code=words[:i]+[list(w)]+words[i+1:]
                    if len(set.intersection(*map(set,code)))>1:continue
                    tried+=1
                    if any(lcs_positions(u,v)>4 for u,v in combinations(code,2)):continue
                    ls=[lcs_dp(u,v) for u,v in combinations(code,2)]
                    assert max(ls)<=4 and len(set.union(*map(set,code)))==14
                    valid+=1
                    if len(examples)<4:examples.append(dict(row=i,old=high,new=x,position=j,words=code,lcs=ls))
    return dict(source_sha256=sha256(source.read_bytes()).hexdigest(),checked=tried,valid=valid,examples=examples)

def summary():
    inputs=shape_inputs()
    rows=[]
    for i,t in enumerate(types):
        p,=Path("parts").glob(f"onecap-{i}-*/result.json")
        r=json.loads(p.read_bytes())
        assert (r["index"],tuple(r["high"]),r["sizes"])==(i,t,len(inputs[t]))
        assert (p.parent/"head.txt").read_bytes()==(out/"head.txt").read_bytes()
        assert int((p.parent/"rigid.exit.txt").read_bytes())==0
        assert set(r["surviving"])<=set(inputs[t])
        rows.append(r)
    result=dict(sizes=sum(r["sizes"] for r in rows),surviving_sizes=sum(len(r["surviving"]) for r in rows),
                surviving_high=[r["high"] for r in rows if r["surviving"]],rows=rows,repair=replace_weak())
    (out/"result.json").write_text(json.dumps(result)+"\n")
    print(json.dumps({k:v for k,v in result.items() if k!="rows"}))

if __name__=="__main__":
    if sys.argv[1]=="summary":summary()
    else:project(int(sys.argv[1]))
