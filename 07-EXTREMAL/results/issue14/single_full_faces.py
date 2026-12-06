from pathlib import Path
import runpy
from functools import cache
mod=runpy.run_path(str(Path(__file__).with_name('local_audit.py'))); opt=[(m,tuple(x or 3 for x in v)) for m,v in mod['tight_tiles']() if v[1:]==(0,0)]
buckets=[[t for t in opt if t[0].bit_length()-1==b] for b in range(27)]
@cache
def cover(board,e):
    if not board:return {()} if e==0 else set()
    if e<=0 or board.bit_count()<3*e:return set()
    return {tuple(sorted((m,)+s)) for m,v in buckets[board.bit_length()-1] if m&board==m for s in cover(board^m,e-1)}
allc=cover(2**27-1,5); allowed={m for c in allc for m in c if m.bit_count()==3};print(len(allc),len(allowed), [tuple(i for i in range(27) if m>>i&1) for m in sorted(allowed)])
assert len(allc)==1 and allowed=={448,1835008}
