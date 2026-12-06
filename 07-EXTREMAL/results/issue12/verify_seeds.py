"""Verify positive m=3 cores and their first attainable offsets without a SAT solver."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import json
import sys

SEEDS = {
    "eight": ("11100022236444755533","76663337452722000111","55443602150777466"),
    "eight-alternative": ("52220005615777333444","11660234713555622","44433370772666511100"),
    "four": ("0111222333","3332221110","2100032132"),
    "four-sat": ("3320321112","0002223313","1132133000"),
}


def ceil_div(x, y):
    return -((-x)//y)


def check_core(words):
    letters = set(words[0])
    if any(set(w) != letters or max(Counter(w).values())>3 for w in words):
        raise ValueError("invalid core multiplicities")
    spectra = [set(combinations(w,4)) for w in words]
    if any(a & b for a,b in combinations(spectra,2)):
        raise ValueError("LCS exceeds three")
    return len(letters)


def frontier(words):
    e = check_core(words)
    entries = []
    for j in range(3):
        for d in range(3,-7,-1):
            b = 2*j+d
            c = [ceil_div(b-len(w),3) for w in words]
            if sum(c) <= 2*(j-e):
                u = max(ceil_div(max(3,e)-j,3),ceil_div(4-b,6),max(c)-j+e)
                entries.append((d,3*u+j))
                break
    return entries


def lcs(a,b):
    row = [0]*(len(b)+1)
    for x in a:
        prev = row.copy()
        for j,y in enumerate(b,1):
            row[j] = max(prev[j],row[j-1],prev[j-1]+int(x==y))
    return row[-1]


def main():
    for name,words in SEEDS.items():
        print(name,list(map(len,words)),frontier(words))
    x,y,z = [list(map(int,w)) for w in SEEDS["eight"]]
    words = [[8]*3+x,[9]*3+y,z+[8]*3+[9]*3]
    for q in range(10,56,3):
        if any(len(w)!=2*q+3 or set(w)-set(range(q)) or max(Counter(w).values())>3 for w in words):
            raise ValueError((q,words))
        values = [lcs(a,b) for a,b in combinations(words,2)]
        if max(values)>3:
            raise ValueError((q,values))
        if q in (10,55):
            print("q",q,"n",len(words[0]),"LCS",values)
            if len(sys.argv)==2:
                p=Path(sys.argv[1])/f"q{q}-optimal.json"
                p.write_text(json.dumps(dict(q=q,m=3,n=len(words[0]),extra_words=words))+"\n",encoding="utf-8")
        words = [[q+i]*3+w+[q+(i-1)%3]*3 for i,w in enumerate(words)]


if __name__ == "__main__":
    main()
