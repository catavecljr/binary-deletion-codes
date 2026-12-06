"""Materialize finite one-step extension searches from the explicitly verified lower words."""

from argparse import ArgumentParser
from collections import Counter
from itertools import permutations
import json
from pathlib import Path
import sys

from cross_witnesses import CASES,build


def fmt(cols):
    return ' '.join(sorted(''.join(map(str,c)) for c in cols))


def main():
    p=ArgumentParser(description=__doc__)
    p.add_argument('small',type=Path)
    p.add_argument('--out',type=Path,required=True)
    a=p.parse_args();a.out.mkdir(exist_ok=True)
    sys.path.insert(0,str(a.small.resolve()))
    from small_witnesses import witness
    source=[(q,witness(q)) for q in (7,8,10,13,16,17)]
    for case in CASES:
        w=build(*case);source.append((w['q'],w['words']))
    for q,words in source:
        counts=[Counter(w) for w in words]
        spec=fmt(tuple(cc[i] for cc in counts) for i in range(q))
        (a.out/f'{q}.txt').write_text(spec+'\n',encoding='ascii')
    bases=[]
    for short in ((1,0,3,2),(1,2,3,0)):
        cols=[tuple(0 if i==d else weak if i==short[d] else 4 for i in range(4))
              for d in range(4) for weak in (3,3,4)]
        assert list(map(sum,zip(*cols)))==[34]*4
        bases.append(fmt(cols))
    (a.out/'12.txt').write_text('\n'.join(bases)+'\n',encoding='ascii')


if __name__=='__main__':main()
