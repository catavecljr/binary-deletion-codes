"""Check stage manifests, exact core partitions and per-query receipts."""
import hashlib
from pathlib import Path
import sys
from types import SimpleNamespace
from q9_search import profile,verify


def inventory(root, head):
    assert (root/"head.txt").read_text().strip()==head
    manifest={}
    for line in (root/"SHA256SUMS").read_text().splitlines():
        digest,p=line.split(None,1)
        name=p.removeprefix("./")
        assert name not in manifest and hashlib.sha256((root/name).read_bytes()).hexdigest()==digest
        manifest[name]=digest
    assert set(manifest)=={p.relative_to(root).as_posix() for p in root.rglob("*") if p.is_file()}-{"SHA256SUMS"}
    assert all((root/x).read_text().strip()=="0" for x in manifest if x.endswith(".exit.txt"))


if __name__=="__main__":
    current,stage=map(Path,sys.argv[1:])
    head=Path("evidence/head.txt").read_text().strip()
    inventory(stage,head)
    for name,decision,label in (("q9","anchor","q9"),("four","four","four"),
                                ("q12","twelve","q12"),("larger","tail","q36")):
        expected=(stage/"baseline"/f"unknown-{label}.txt").read_text().splitlines()
        for i in range(12):
            shard=current/f"core-{i}-{head}"
            if name=="q9":
                inventory(shard,head)
            data=(shard/f"{name}.stdout").read_text().splitlines()
            assert data==expected[i::12]
            verify(SimpleNamespace(out=shard/decision,stop_at_witness=False),[profile(s) for s in data])
    print("All 12 partitions and their solver receipts verified")
