"""Check the real four-low-projection face and the support-eleven column base."""
from itertools import combinations,combinations_with_replacement
from collections import Counter
import json
from earlier import square
from finite_field import lcs_dp,lcs_lis
from projected_price import rank


def main():
    a,b,c=square(0)
    high=(7,8,9,10)
    a=list(high)+[x for x in a if x]
    b=[x for x in b if x]+list(high)
    c=[j for x in c for j in ([x] if x else [t for t in reversed(high) for _ in range(4)])]
    words=[a,b,c]+[[t]*4 for t in high]
    pair=Counter()
    for u,v in combinations(words,2):
        n=lcs_dp(u,v)
        assert n==lcs_lis(u,v) and n<=4
        pair[n]+=1
    assert all(lcs_lis(u,v)==4 for u,v in combinations(words[:3],2))
    assert all([w.count(t) for w in words[:3]]==[1,1,4] for t in high)
    assert [sum(x<7 for x in w) for w in words[:3]]==[24,24,15]
    # Aggregate equivalent triples instead of recomputing their ranks repeatedly.
    base=[]
    for f in combinations_with_replacement(range(1,5),11):
        p=sum(rank(t)*n for t,n in Counter(combinations(f,3)).items())
        base.append(p-12*sum(f)-8*len(f)+120)
    assert len(base)==364 and min(base)==20
    print(json.dumps(dict(three_words=words[:3],seven_word_pair_lcs=dict(pair),large_columns=len(base),minimum_margin=min(base))))


if __name__=='__main__':main()
