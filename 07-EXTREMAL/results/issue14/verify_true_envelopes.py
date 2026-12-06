"""Positive controls for q19 envelopes. Compute ranks from the complete words."""
from itertools import combinations, product
from pathlib import Path
import argparse
import json
import subprocess
import tempfile

PAIRS = ((0,1),(0,2),(1,2))
CUBE = set(product(range(1,4),repeat=3))


def endpoint_table(left,right):
    # dp[i][j] uses exactly the first i and j positions (zero-based word positions).
    dp=[[0]*(len(right)+1) for _ in range(len(left)+1)]
    match={}
    for i,x in enumerate(left):
        for j,y in enumerate(right):
            d=dp[i][j]+int(x==y)
            dp[i+1][j+1]=max(dp[i][j+1],dp[i+1][j],d)
            if x==y:
                match[i,j]=dp[i][j]+1
    return match,dp[-1][-1]


def mask(points):
    return sum(1<<(9*(i-1)+3*(j-1)+k-1) for i,j,k in points)


def run_case(words,anchors):
    positions={x:[[i for i,y in enumerate(w) if x==y] for w in words]
               for x in sorted(set.intersection(*map(set,words)))}
    tables,lcs=zip(*(endpoint_table(words[i],words[j]) for i,j in PAIRS))
    assert max(lcs)<=3
    points={x:{pos:tuple(tab[pos[i],pos[j]] for (i,j),tab in zip(PAIRS,tables))
               for pos in product(*indices)} for x,indices in positions.items()}
    actual={x:set(row.values()) for x,row in points.items()}
    all_used=set.union(*actual.values())
    assert sum(map(len,actual.values()))==len(all_used)
    holes=CUBE-all_used
    checked_real_selections=0
    records=[]
    for x,index in positions.items():
        # This deliberately checks all southwest and northeast entries, independently
        # of the C++ implementation's extrema at two corners.
        def feasible(p,cut):
            for (i,j),tab,r in zip(PAIRS,tables,p):
                for u,pos_u in enumerate(index[i]):
                    for v,pos_v in enumerate(index[j]):
                        other=tab[pos_u,pos_v]
                        if u<cut[i] and v<cut[j] and other>=r:
                            return False
                        if u>=cut[i] and v>=cut[j] and other<=r:
                            return False
            return True
        for y,choices in points.items():
            if y==x:continue
            for pos,p in choices.items():
                realcut=[sum(t<s for t in axis) for axis,s in zip(index,pos)]
                assert feasible(p,realcut)
                checked_real_selections+=1
        cuts=list(product(*(range(len(axis)+1) for axis in index)))
        possible={p for p in CUBE if any(feasible(p,c) for c in cuts)}
        forced=CUBE-actual[x]-possible
        assert forced<=holes
        records.append(dict(letter=x,type=''.join(str(len(t)) for t in index),
                            own=mask(actual[x]),forced=mask(forced)))
    # The edge-only letters are kept in the DP and are absent from per-face private sums.
    report=dict(lcs=lcs,occupied=len(all_used),holes=mask(holes),letters=records,real_selection_checks=checked_real_selections)
    if anchors is None:
        return report
    private=set(positions)-set(anchors)
    lengths=[sum(w.count(x) for x in private) for w in words]
    costs={(1,1,3):1,(1,2,3):2,(1,3,3):3}
    types=[tuple(len(v) for v in positions[x]) for x in anchors]
    prices=[costs[tuple(sorted(v))] for v in types]
    slack=27-sum(prices)-3*(sum(lengths)-6*len(private))
    target=[*(int(''.join(map(str,v))) for v in types),slack,
            *(mask(actual[x]) for x in anchors),len(private),*lengths]
    assert slack in (0,1) and len(holes)<=slack
    report['batch_target']=target
    return report


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('square',type=Path,help='original m3-q9.json')
    parser.add_argument('--batch',type=Path)
    parser.add_argument('--rules',type=Path)
    args=parser.parse_args()
    words=json.loads(args.square.read_text(encoding='utf-8-sig'))['extra_words']
    second=[list(w) for w in words]
    second[1].remove(0)
    cases=[run_case(w,(0,4)) for w in (words,second)]
    assert cases[0]['occupied']==27 and cases[1]['occupied']==26
    if bool(args.batch)!=bool(args.rules):
        parser.error('--batch and --rules must be supplied together')
    if args.batch:
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/'positive-targets.txt'
            path.write_text(''.join(' '.join(map(str,c['batch_target']))+'\n' for c in cases),encoding='ascii')
            call=subprocess.run([str(args.batch.resolve()),str(args.rules.resolve()),str(path)],
                                check=True,capture_output=True,text=True)
            expected={tuple(c['batch_target'])+(1,) for c in cases}
            assert {tuple(map(int,s.split())) for s in call.stdout.splitlines()}==expected
            print(call.stdout.strip())
    sparse=run_case([[1,0,0,0],[0,1,0,0],[0,0,0,1]],None)
    assert any(row['forced'] for row in sparse['letters'])
    cases.append(sparse)
    print(json.dumps(cases,separators=(',',':')))


if __name__=='__main__': main()
