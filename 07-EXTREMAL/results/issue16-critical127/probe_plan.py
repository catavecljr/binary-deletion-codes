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
from direct_summary import seven
prior=seven()
remaining=sorted(set(totals["remaining"])-set(prior))
assert len(remaining)==138 and len(prior)==7
for i in remaining:
    (out/f"global-{i}.jsonl").write_text(json.dumps(cores[i])+"\n")
tags=[f"global-{i}" for i in remaining]
(out/"selection.json").write_text(json.dumps(dict(source=source,all_geometries=sorted(totals["remaining"]),scheduled=remaining,probes=tags))+"\n")
print(json.dumps(tags))
