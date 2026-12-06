"""Local word checks and the integer coefficients for the finite upper bound."""
from itertools import combinations, permutations, product
from math import comb
import json

def triples(word):
    return set(combinations(word, 3))

def zone_check():
    words = [sorted(set(map("".join, permutations(x)))) for x in ("AABB", "AABB", "ABB")]
    patterns = set()
    for group in product(*words):
        if any(triples(x) & triples(y) for x,y in combinations(group,2)):
            continue
        patterns.add(group)
    expected = {("AABB", "BBAA", "BAB"), ("BBAA", "AABB", "BAB")}
    if patterns != expected:
        raise ValueError(patterns)
    return sorted(patterns)

def margin(h,c):
    count = sum(comb(c,t)*comb(h-c,3-t)*p for t,p in enumerate((1,1,2,4)))
    return 14 + 2*count + 4*comb(c,3) + int((h,c)==(4,3)) - 13*(h+c-4)

def main():
    rows = [[margin(h,c) for c in range(h+1)] for h in range(9)]
    if min(map(min,rows)) < 0 or 2*comb(9,3) != 13*(18-4)-14:
        raise ValueError(rows)
    print(json.dumps(dict(zones=zone_check(),rows=rows,minima=list(map(min,rows))),indent=2))

if __name__ == "__main__":
    main()
