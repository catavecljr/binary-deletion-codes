"""Fast independent permutation oracle; run with the fixed_pair executable."""
import itertools
import json
import random
import subprocess
import sys


def lcs(a,b):
    dp=[0]*(len(b)+1)
    for x in a:
        old,dp=dp,[0]
        for j,y in enumerate(b):
            dp.append(old[j]+1 if x==y else max(old[j+1],dp[-1]))
    return dp[-1]


def batch(rows,*args):
    result=subprocess.run([sys.argv[1],*args],input="\n".join(rows)+"\n",
                          text=True,check=True,capture_output=True)
    return [json.loads(s) for s in result.stdout.splitlines()]


def main():
    rng=random.Random(23017)
    data=[];expect=[]
    while len(data)<150:
        ab=["".join(rng.choice("012") for _ in range(rng.randint(4,8))) for _ in range(2)]
        target=[rng.randint(0,3) for _ in range(3)]
        if sum(target)>7 or max(w.count(c) for w in ab for c in "012")>4:continue
        chars="".join(str(i)*n for i,n in enumerate(target))
        feasible=lcs(*ab)<=4 and any(all(lcs(w,seq)<=4 for w in ab)
            for seq in set(itertools.permutations(chars)))
        data.append(" ".join([*ab,"".join(map(str,target))]));expect.append(feasible)
    for opts in [(),("--plain",),("--cache","0")]:
        rec=batch(data,"0",*opts)
        assert len(rec)==len(expect)
        for text,yes,r in zip(data,expect,rec):
            assert r["status"]==("SAT" if yes else "UNSAT")
            if yes:
                a,b,t=text.split();x,y,z=r["words"]
                assert (x,y)==(a,b) and all(z.count(str(i))==int(v) for i,v in enumerate(t))
                assert max(lcs(u,v) for u,v in itertools.combinations((x,y,z),2))<=4
    assert batch(["0123 3210 1111"],"1")[0]["status"]=="UNKNOWN"
    case=["66661111222888833000044445555 77775555444433330088822221111 03281403281540328540366667777",
          "66661111222233000044445555 77775555444433330022221111 03214032154032540366667777"]
    assert [r["status"] for r in batch(case,"1000","--from-three")]==["UNSAT","SAT"]
    print("150 direct-oracle cases x 3 modes, budget cutoff, q8 witness and q9 fixed-row exclusion passed")


if __name__=="__main__":
    main()
