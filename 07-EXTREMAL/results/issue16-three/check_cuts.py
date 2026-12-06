"""Independent tests on cut-filtered catalogue witnesses and prior raw totals."""
from itertools import product
import json
from pathlib import Path
import sys
from pack_catalog import actual,PAIRS

FULL=(1<<64)-1


def excluded_cells(col,ms):
    occupied=actual(col,ms)
    possible=occupied
    for cuts in product(*(range(n+1) for n in col)):
        axes=[]
        for s,(u,v) in zip(ms,PAIRS):
            i,j=cuts[u],cuts[v]
            lo=1+int(s[(i-1)*col[v]+j-1]) if i and j else 1
            hi=int(s[i*col[v]+j])-1 if i<col[u] and j<col[v] else 4
            axes.append(range(lo,hi+1))
        for x,y,z in product(*axes):
            possible|=1<<(16*(x-1)+4*(y-1)+z-1)
    return occupied,FULL^possible


def audit(folder,ref):
    verified=0
    for p in sorted(folder.glob("*.tsv")):
        data=json.loads(Path(str(p)+".json").read_text())
        old=json.loads((ref/(p.name+".json")).read_text())
        s=data["extra"]
        assert data["rule"]=="cut-holes" and data["parts"]==1 and data["type"]==old["type"]
        assert data["matrix_counts"]==old["matrix_counts"] and data["pairs"]==old["pairs"]
        upto=min(data["cap"],old["cap"])
        assert data["raw_counts"][:upto+1]==[row[0] for row in old["by_size"][:upto+1]]
        assert all(a>=b[0]>=b[1] for a,b in zip(data["raw_counts"],data["by_size"],strict=True))
        # Compare representative holes for a deterministic sample. Several
        # different matrix triples may realize a single occupancy mask.
        rows=p.read_text().splitlines()
        if not rows:
            continue
        sample=[rows[i].split() for i in sorted({0,len(rows)//4,len(rows)//2,3*len(rows)//4,len(rows)-1})]
        selected={int(row[0],16):[] for row in sample}
        with Path(str(p)+".holes").open() as fp:
            for line in fp:
                mask,hole,*mats=line.split()
                a,b=int(mask,16),int(hole,16)
                assert len(mats)==3
                if a in selected:
                    assert excluded_cells(tuple(map(int,data["type"])),mats)==(a,b)
                    selected[a].append(b)
        for raw,*ms in sample:
            m,h=excluded_cells(tuple(map(int,data["type"])),ms)
            assert m==int(raw,16) and m.bit_count()+h.bit_count()<=data["lower"]+s
            assert any(g&~h==0 for g in selected[m])
            verified+=1
    print(json.dumps(dict(independently_rebuilt_representatives=verified)))


if __name__=="__main__":
    audit(Path(sys.argv[1]),Path(sys.argv[2]))
