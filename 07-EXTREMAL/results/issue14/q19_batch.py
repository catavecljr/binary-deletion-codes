"""Translate the two certified strong-face joins into local weak-face tests."""
from pathlib import Path
from functools import cache
import argparse
import json


def load(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))


def panels(index,row):
    left,right,a,b,c,d=row
    marks=(113,113) if index==0 else (113,123)
    slack=1-index
    return ((*marks,slack,a,b,*left),(*marks,slack,c,d,*right))


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('command',choices=['emit','join'])
    ap.add_argument('pure',type=Path);ap.add_argument('mixed',type=Path)
    ap.add_argument('results',nargs='?',type=Path)
    opts=ap.parse_args()
    shapes=[load(opts.pure),load(opts.mixed)]
    targets=sorted({case for i,rows in enumerate(shapes) for r in rows for case in panels(i,r)})
    if opts.command=='emit':
        for case in targets:print(*case)
    else:
        data={tuple(line[:-1]):line[-1] for line in (list(map(int,s.split())) for s in
              opts.results.read_text(encoding='utf-8-sig').splitlines() if s.strip())}
        assert set(data)==set(targets)
        report=[]
        for i,rows in enumerate(shapes):
            local={case for r in rows for case in panels(i,r)}
            survivors=[r for r in rows if all(data[x] for x in panels(i,r))]
            report.append(dict(layout=i,local=len(local),local_pass=sum(data[c] for c in local),
                               joined=len(rows),joined_pass=len(survivors),survivors=survivors))
        print(json.dumps(report,separators=(',',':')))


if __name__=='__main__': main()
