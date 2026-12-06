"""Choose actual three-row subproblems shared by many of the remaining four-row spectra."""
from collections import defaultdict
from itertools import combinations
from pathlib import Path
import json
import sys

HERE=Path(__file__).resolve().parent
sys.path[:0]=[str(HERE.parent/'issue16-three'),str(HERE.parent/'issue16-four-small')]
from charge_lp import rank
from experiment import solve
from q9_search import canonical,fmt


def cover():
    incidence=defaultdict(set)
    scopes={}
    for q,n,label in ((12,36,'enumerate'),(14,41,'fourteen'),(17,48,'seventeen')):
        all_rows=set()
        complete=True
        folders=sorted(Path('inputs').glob('middle-orient-*'))
        assert len(folders)==12
        for folder in folders:
            complete &= int((folder/(label+'.exit.txt')).read_text())==0
            all_rows.update(line.strip() for line in (folder/(label+'.stdout')).read_text().splitlines() if line.strip())
        scopes[q]=dict(n=n,complete=complete,tables=len(all_rows))
        for row in sorted(all_rows):
            cols=tuple(tuple(map(int,c)) for c in row.split())
            assert len(cols)==q and all(sum(c[r] for c in cols)==n for r in range(4))
            for face in combinations(range(4),3):
                proj=tuple(tuple(c[r] for r in face) for c in cols if all(c[r] for r in face))
                if proj:
                    incidence[canonical(proj)].add((q,row))
    need=set().union(*incidence.values())
    tasks=[]
    while need and len(tasks)<32:
        p=max(incidence,key=lambda c:(len(incidence[c]&need),sum(map(rank,c)),-len(c),c))
        hit=incidence[p]&need
        assert hit
        tasks.append(dict(profile=fmt(p),tables=sorted(hit),rank=sum(map(rank,p))))
        need-=hit
    return scopes,tasks,sorted(need)


if __name__=='__main__':
    part=int(sys.argv[1]); assert 0<=part<8
    scope,tasks,remaining=cover()
    (Path('evidence')/'plan.json').write_text(json.dumps(dict(scopes=scope,tasks=tasks,remaining=remaining))+'\n')
    for i in range(part,len(tasks),8):
        task=tasks[i]
        r=solve(task['profile'],'word',160,Path('evidence')/f'case-{i}',Path('solver/bin'),Path('.'))
        print(json.dumps(dict(index=i,profile=task['profile'],tables=len(task['tables']),status=r['status'],exit=r['exit'],proof_exit=r.get('proof_exit'))),flush=True)
