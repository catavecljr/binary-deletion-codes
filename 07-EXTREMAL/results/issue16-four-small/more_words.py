"""Attempt extensions of literal quartets. Only an independently checked quartet improves a bound."""
from itertools import combinations
import json
from pathlib import Path
import subprocess
import sys

from cross_letter import quartet
from four_frontier import make
from four_orders import bit_lcs

LITERALS={
    3: ["0000112222","0210210210","1111220000","2222001111"],
    5: ["331131310002222","222324034034034","010101044443333","444420202011211"],
    6: ["13353340002011222","22224550044033335","33111103055545444","44445525252131101"],
}


def main(q,exe):
    sources=[LITERALS[q]] if q in LITERALS else []
    for f in range(1,4):
        for s in (0,2,3,5):
            if 4*f+s==q:
                a=make(f,s)
                sources.append(["".join(chr(48+x) for x in w) for w in a["words"]])
        if 4*f+1==q:
            a=quartet(f,3 if f<=2 else 2)
            sources.append(["".join(chr(48+x) for x in w) for w in a["words"]])
    if not sources:
        return
    words=max(sources,key=lambda w:len(w[0]))
    n=len(words[0])
    assert max(bit_lcs(a,b) for a,b in combinations(words,2))<=4
    print(json.dumps(dict(q=q,n=n,status="SAT",words=words)),flush=True)
    for trial in range(24):
        cmd=[str(exe),str(q),str(n+1),str(1000*q+trial),"120000",*words]
        run=subprocess.run(cmd,capture_output=True,text=True)
        print(json.dumps(dict(command=cmd,exit=run.returncode,stdout=run.stdout,stderr=run.stderr)),flush=True)
        run.check_returncode()
        row=json.loads(run.stdout)
        if row["status"]=="SAT":
            words=row["words"]
            n=row["n"]
            assert all(len(w)==n and all(w.count(x)<=4 and 0<=ord(x)-48<q for x in w) for w in words)
            assert max(bit_lcs(a,b) for a,b in combinations(words,2))<=4
            print(json.dumps(dict(q=q,n=n,status="SAT",words=words)),flush=True)


if __name__=="__main__":
    main(int(sys.argv[1]),Path(sys.argv[2]).resolve())
