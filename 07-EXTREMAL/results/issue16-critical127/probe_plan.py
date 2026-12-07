"""Read both original finite censuses, verify component cuts, and choose new probe geometries."""
from collections import defaultdict
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile
import json
import subprocess
import sys

from k127_partial_core import reductions

here=Path(__file__).resolve().parent
out=Path("evidence")
source="81ddd352bb580e54a4c251655078f54c89955c9e"
def original(stem,member,digest):
    raw=here/(stem+".zip")
    assert sha256(raw.read_bytes()).hexdigest()==digest
    with ZipFile(raw) as z:
        assert z.read("head.txt").decode().strip()==source
        manifest={}
        for line in z.read("SHA256SUMS").decode().splitlines():
            want,n=line.split(maxsplit=1)
            n=n.removeprefix("./")
            assert n not in manifest and sha256(z.read(n)).hexdigest()==want
            manifest[n]=want
        assert set(manifest)==set(z.namelist())-{"SHA256SUMS"}
        assert all(int(z.read(n))==0 for n in manifest if n.endswith(".exit.txt"))
        return z.read(member)
data=subprocess.check_output(["zstd","-qdc"],input=original("k127-cores","cores.jsonl.zst","7c370daf4bfb805633efcb9504b7d2b8c645d344bb389d3564e133ec3a4850cb"))
assert sha256(data).hexdigest()=="247a18311addd7f48d567992acfd88b811488de7aec8fd37ed3aab201ef720b7"
cores=list(map(json.loads,data.splitlines()))
totals=json.loads(original("k127-totals","sum.stdout","d15db266d9b5977e8a1d568a7d2fe26179814cae7cd2f0b20d4ae30eee757382"))
assert len(cores)==5428 and len(totals["remaining"])==145
by=defaultdict(list)
dropped={}
for i in totals["remaining"]:
    proof=next(reductions(cores[i]),None)
    if proof is None:by[cores[i]["profile"]].append(i)
    else:dropped[i]=proof
pick=[min(v,key=lambda i:(cores[i]["k"],len(cores[i]["faces"]),i)) for _,v in sorted(by.items())]
assert len(dropped)==67 and pick==[342,1935,3097,4123,4818,5319,5377]
subprocess.run([sys.executable,"-B",str(here/"k127_small_two.py"),"--out",str(out/"tiny.jsonl")],check=True)
tiny=list(map(json.loads,(out/"tiny.jsonl").read_bytes().splitlines()))
assert len(tiny)==4
records=[dict(tag="local-"+str(i),core=tiny[i]) for i in (1,2)]
records += [dict(tag="global-"+str(i),core=cores[i]) for i in pick]
for r in records:
    # Every worker re-encodes just its four-to-nine-row core as line zero.
    (out/(r["tag"]+".jsonl")).write_text(json.dumps(r["core"])+"\n")
(out/"selection.json").write_text(json.dumps(dict(source=source,by_profile=dict(by),component_exclusions=dropped,probes=[r["tag"] for r in records]))+"\n")
print(json.dumps([r["tag"] for r in records]))
