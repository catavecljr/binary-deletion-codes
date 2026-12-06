"""Recover tableau cells directly from weak subsequences; check the binary lower witness."""
from itertools import combinations
from math import factorial, prod


def extensions(m, cells=()):
    if len(cells) == m*m:
        yield cells
        return
    for i in range(m):
        for j in range(m):
            if (i,j) in cells or (i and (i-1,j) not in cells) or (j and (i,j-1) not in cells):
                continue
            yield from extensions(m,cells + ((i,j),))


def main():
    for m in (1,2,3):
        seen = set()
        for cells in extensions(m):
            w = tuple(m+i-j for i,j in cells)
            recovered = []
            for end, val in enumerate(w):
                up = max((recovered[t][0]+1 for t in range(end) if w[t]<=val), default=0)
                down = max((recovered[t][1]+1 for t in range(end) if w[t]>=val), default=0)
                recovered.append((up,down))
            if tuple(recovered) != cells or w in seen:
                raise ValueError((w,cells))
            seen.add(w)
        size = factorial(m*m)//prod(i+j+1 for i in range(m) for j in range(m))
        if len(seen) != size:
            raise ValueError((m,size))
        print(f"side={m} recovered={len(seen)}")
    words = ["0"*18,"1"*18,"0"*9+"1"*9,"1"*9+"0"*9,"01"*9]
    balls = [set(combinations(w,11)) for w in words]
    if any(x & y for x,y in combinations(balls,2)):
        raise ValueError("overlap in lower witness")
    print("binary n=18 retained=11 words=",words,"ball sizes=",list(map(len,balls)))


if __name__ == "__main__":
    main()
