"""On a face containing 444, every other 244/344 has the same short row."""
from itertools import combinations

FACES = [v for v in combinations(range(4), 3) if v != (0, 1, 2)]


def condition(original,fixed,sig):
    types,old,E,s,A,b=original
    u=list(old);E=list(E);s=list(s)
    for face,weak in zip(FACES,sig):
        def status(c):
            t=tuple(c[i] for i in face)
            if t==(4,4,4):return 'full'
            if weak>=0 and t.count(4)==2 and min(t)>=2 and t[weak]==4:return 'conflict'
            return 'ok'
        first=[status(c) for c in fixed]
        if 'conflict' in first or weak<0 and 'full' in first:return None
        mask=[]
        for i,c in enumerate(types):
            kind=status(c);mask.append(int(kind=='full'))
            if kind=='conflict' or weak<0 and kind=='full':u[i]=0
        if weak>=0:
            goal=1-first.count('full')
            if goal<0 or sum(n*v for n,v in zip(u,mask))<goal:return None
            E.append(mask);s.append(goal)
    return [types,u,E,s,A,b]
