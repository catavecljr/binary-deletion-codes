import json,sys
from collections import Counter
from itertools import combinations
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"issue16-four-small"))
from profile_batch import solve
kernel="0444 1231 4044 3133 2212 4314 4324 4404"
out=Path("evidence")
def lcs(a,b):
    row=[0]*(len(b)+1)
    for x in a:
        prev=row;row=[0]
        for j,y in enumerate(b):row.append(prev[j]+1 if x==y else max(row[-1],prev[j+1]))
    return row[-1]
results=[]
for i,ch in enumerate(kernel):
    if ch in "0 ":continue
    profile=kernel[:i]+str(int(ch)-1)+kernel[i+1:]
    folder=out/f"minus-{i}"
    dec=solve([profile],Path("solver/bin"),folder,90)
    if dec["status"]=="SAT":
        w=dec["words"];columns=profile.split()
        assert len(w)==4 and dec["exit"]==10
        for r,a in enumerate(w):
            assert Counter(a)==+Counter({j:int(c[r]) for j,c in enumerate(columns)})
        pairs=[lcs(a,b) for a,b in combinations(w,2)]
        assert pairs==dec["lcs"] and max(pairs)<=4
    elif dec["status"]=="UNSAT":
        assert (dec["exit"],dec["proof_exit"])==(20,0)
        assert "s VERIFIED" in (folder/"verify.stdout").read_text().splitlines()
    else:assert dec["status"]=="UNKNOWN"
    results.append(dict(column=i//5,row=i%5,decision=dec))
    print(profile,dec["status"],flush=True)
assert len(results)==sum(c in "1234" for c in kernel)==29
(out/"results.json").write_text(json.dumps(results)+"\n")
print(Counter(x["decision"]["status"] for x in results))
