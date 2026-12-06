"""Four length-73 words on 29 letters, with ordinary pairwise LCS verification."""
from itertools import combinations
import json
from math import prod


def local_seed():
    # Labels 0..5, skipping the upper right corner (i-j=-3).
    grid = [i-j+2 for i in range(4) for j in range(4) if (i,j)!=(0,3)]
    # Split the central label (2) into actual letters 2=a and 6=b.
    u = [ch for x in range(6) for ch in ([2]+[6]*4 if x==2 else [x]*4)]
    v = [ch for x in reversed(range(6)) for ch in ([2]*4+[6]*3 if x==2 else [x]*4)]
    w = [ch for x in grid for ch in ([6,2] if x==2 else [x])]
    return u,v,w


def words():
    u,v,w=local_seed()
    rows=[[] for _ in range(4)]
    for omitted in range(4):
        group=sorted(set(range(4))-{omitted})
        short=omitted^1
        lo,hi=sorted(set(group)-{short})
        for i,word in ((lo,u),(hi,v),(short,w)):
            derivative=prod(i-j for j in group if j!=i)
            rows[i].append((derivative,[7*omitted+x for x in word]))
    full=[[ch for _,seg in sorted(row) for ch in seg] for row in rows]
    full[0]=[28]*4+full[0]
    full[2]+=[28]*4
    return full


def lcs(s,t):
    row=[0]*(len(t)+1)
    for a in s:
        prev=0
        for j,b in enumerate(t,1):
            old=row[j]
            row[j]=prev+1 if a==b else max(row[j-1],old)
            prev=old
    return row[-1]


def main():
    alphabet="0123456789ABCDEFGHIJKLMNOPQRS"
    full=words()
    encoded=["".join(alphabet[x] for x in row) for row in full]
    counts=[[row.count(x) for x in range(29)] for row in full]
    lens=[lcs(a,b) for a,b in combinations(full,2)]
    assert list(map(len,local_seed()))==[25,27,19]
    assert all(len(row)==73 for row in full) and set.union(*map(set,full))==set(range(29))
    assert all(max(row)==4 for row in counts) and lens==[4]*6
    print(json.dumps(dict(alphabet=alphabet, words=encoded, lengths=list(map(len,full)),
                          pair_lcs=lens, maximum_multiplicity=list(map(max,counts)))))


if __name__=="__main__":
    main()
