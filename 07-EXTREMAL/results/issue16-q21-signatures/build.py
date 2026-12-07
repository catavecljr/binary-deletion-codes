"""Discover exact certificates for every signature of one forced-face extension."""
import argparse
from collections import Counter
import json
from pathlib import Path
import time

from check import SIGS, anchor_text, prerequisites
from discover import proof
from geometry import model
from signature import condition
from trees import replay


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('index',type=int,choices=range(17))
    p.add_argument('out',type=Path);p.add_argument('--seconds',type=int,default=120)
    a=p.parse_args();bans,groups=prerequisites();fixed=groups[a.index]
    original=model(21,57,anchor_text(fixed),bans)
    ledger=[]; totals=Counter()
    for sig in SIGS:
        data=condition(original,fixed,sig)
        if data is None:
            tree={'domain':True}; stats=Counter(domain=1)
        else:
            low=[0]*len(data[1]);high=data[1]
            tree=proof(fixed,data,bans,low,high,time.monotonic()+a.seconds,Counter())
            stats=replay(tree,fixed,data,bans,low,high)
        totals.update(stats)
        ledger.append(dict(signature=sig,tree=tree))
        print(json.dumps(dict(index=a.index,signature=sig,stats=stats)),flush=True)
    a.out.mkdir(parents=True,exist_ok=True)
    output=a.out/f'anchor-{a.index:02d}.json'
    output.write_text(json.dumps(dict(index=a.index,anchor=anchor_text(fixed),cells=ledger),separators=(',',':'))+'\n',encoding='ascii')
    print(json.dumps(dict(index=a.index,nodes=totals,open=totals['open'])),flush=True)
    assert totals['open']==0, (a.index,totals)


if __name__=='__main__':main()
