"""Export the complete local ten-word block and the prescribed roles for k=216."""
import json
from math import comb
from pathlib import Path
import sys
from fan_onset import arrange


def write(destination,smoke=False):
    if smoke:
        destination.write_text("4 28 72\n1 1 1 1\n0\n0\n0\n",encoding="ascii")
        return
    raw=destination.with_suffix(".json")
    k,s=216,136
    summary=arrange(k,s,raw)
    plan=json.loads(raw.read_text())
    assert plan["fan_sizes"]==[8] and not plan["weak"]
    block=json.loads(Path(__file__).with_name("fan-words.json").read_text())
    q=7*comb(k,3)+s
    n=24*comb(k-1,2)+5
    with destination.open("w",encoding="ascii") as out:
        print(k,q,n,file=out)
        print(*plan["quotas"],file=out)
        print(1,file=out)
        print(block["k"],block["q"],file=out)
        for i,w in enumerate(block["rows"]):
            print(i,len(w),*w,file=out)
        print(len(plan["splits"]),file=out)
        for row in plan["splits"]:print(*row,file=out)
        print(len(plan["edges"]),file=out)
        for edge in plan["edges"]:print(*edge,file=out)
    print(json.dumps(dict(k=k,q=q,n=n,pairs=comb(k,2),**{"plan":summary})))


if __name__=="__main__":
    write(Path(sys.argv[1]),sys.argv[2:]==["--smoke"])
