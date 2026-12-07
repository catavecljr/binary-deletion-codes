"""Check the sizes, spectra and common ternary projection of the low-support branches."""
from hashlib import sha256
from itertools import combinations
import argparse
import json
from pathlib import Path
import sys


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('results',type=Path)
    p.add_argument('dir',type=Path)
    p.add_argument('q',type=int,choices=(14,18))
    a=p.parse_args()
    sys.path.insert(0,str((a.results/'issue16-three').resolve()))
    from q9_search import embedding,profile
    q=a.q
    stages=(('one',9,1,0),('two',144,25,5),('two-rigid',5,3,1),
            ('two-exact',1,1,1),('three',17544,5262,65),('three-rigid',65,57,25),
            ('three-exact',25,24,6)) if q==14 else (
            ('one',24,0,0),('two',20,2,1),('two-rigid',1,0,0),
            ('two-exact',0,0,0),('three',2112,88,20),('three-rigid',20,4,0),
            ('three-exact',0,0,0))
    def get(k):return a.dir/f'{q}-{k}'
    for s,count,local,kept in stages:
        data=json.loads(get(s+'.json').read_text())
        assert data['counts'].get('sizes',0)==count and data['counts'].get('local',0)==local and data['surviving_sizes']==kept,(s,data)
        assert len(get(s+'.txt').read_text().splitlines())==kept
    assert json.loads(get('two.json').read_text())['counts']['orbits']==1996
    assert json.loads(get('two.json').read_text())['counts']['binary']==1970
    two=get('two-tables.txt').read_text().splitlines()
    three=get('three-tables.txt').read_text().splitlines()
    output=dict(q=q,universal_two=two,universal_three=three,shared_face=[])
    if q==14:
        assert two==['0344 0344 0444 2244 3044 3044 4044 4403 4403 4404 4422 4430 4430 4440']
        assert len(three)==9 and sha256(('\n'.join(three)+'\n').encode()).hexdigest()=='3eec76fcc08591d5cc5477d92e9196e42cb8f3ae0bcbf05eb9528e3bee8cd231'
        patterns=[(set(row['tables']),row['size']) for row in json.loads(get('three-exact.json').read_text())['table_groups']]
        assert sorted(len(x) for x,_ in patterns)==[1,1,1,1,1,4]
        core=profile('224 442 443 443 444')
        for line in three:
            cols=tuple(tuple(map(int,c)) for c in line.split())
            assert len(cols)==14 and all(sum(c[i] for c in cols)==40 for i in range(4))
            for ids in combinations(range(4),3):
                face=tuple(tuple(c[i] for i in ids) for c in cols)
                match=embedding(core,face)
                if match:
                    perm,source=match
                    actual=tuple(ids[r] for r in perm)
                    assert len(source)==len(set(source))==len(core)
                    assert all(c[r]<=cols[col][actual[r]] for c,col in zip(core,source) for r in range(3))
                    output['shared_face'].append(dict(table=line,coordinates=actual,columns=source))
                    break
            else:
                raise ValueError('missing common obstruction')
    else:
        assert not two and not three
    get('summary.json').write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps(dict(q=q,universal_one=0,universal_two=len(two),universal_three=len(three),common_embeddings=len(output['shared_face']))))


if __name__=='__main__':
    main()
