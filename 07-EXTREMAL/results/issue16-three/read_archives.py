"""Verify and unpack the actual GitHub ZIPs used as preliminary search receipts."""
import hashlib
import io
import json
from pathlib import Path, PurePosixPath
import sys
import zipfile

PIN="d12567ba6ec2d623a371c2d887b3ab742c2a06b3b935e9ec9ded1bc828132471"
RUNS={47661767932:"65bbf6f4d9650600a0e4047c9a5e17936ae13b12",
      47662902449:"2b51088c0c40a6c53f3bcde8370cf1475f1053f9"}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def checked_archive(data, target, head, tree=None):
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        keys=[k for k in z.namelist() if not k.endswith("/")]
        assert len(keys)==len(set(keys))
        assert all(not PurePosixPath(k).is_absolute() and ".." not in PurePosixPath(k).parts and
                   ":" not in k and "\\" not in k for k in keys)
        assert z.read("head.txt").decode().strip()==head
        seen=set()
        for line in z.read("SHA256SUMS").decode().splitlines():
            digest,k=line.split(None,1)
            k=k.removeprefix("./")
            assert k not in seen and sha(z.read(k))==digest
            seen.add(k)
        assert seen==set(keys)-{"SHA256SUMS"}
        assert all(z.read(k).strip()==b"0" for k in keys if k.endswith(".exit.txt"))
        if tree is None:
            z.extractall(target)
        else:
            for k in keys:
                if k.startswith(tree):
                    p=target/k[len(tree):]
                    p.parent.mkdir(exist_ok=True,parents=True)
                    p.write_bytes(z.read(k))


def unpack(archive, dest):
    assert sha(archive.read_bytes())==PIN
    with zipfile.ZipFile(archive) as bundle:
        manifest=json.loads(bundle.read("manifest.json"))
        assert {r["run"]:r["head"] for r in manifest}==RUNS
        ids=set()
        for run in manifest:
            assert run["status"]=="success" and run["branch"]=="collab/issue16-three-seeds"
            for a in run["artifacts"]:
                aid=str(int(a["id"]))
                assert aid not in ids and a["name"].endswith(run["head"])
                data=bundle.read(aid+".zip")
                assert sha(data)==a["sha256"]
                ids.add(aid)
                checked_archive(data,dest/str(run["run"])/aid,run["head"])
        assert len(ids)==21 and set(bundle.namelist())=={"manifest.json"}|{k+".zip" for k in ids}
    print(json.dumps(dict(archive_sha256=PIN,artifacts=len(ids),runs=RUNS)))


if __name__=="__main__":
    if len(sys.argv)==4 and sys.argv[3]=="--anchors":
        data=Path(sys.argv[1]).read_bytes()
        assert sha(data)=="4e40af0bd9f485efbf6e47647e1c5853c7eb09b20b09f6915f7a8a0b5f4a22db"
        checked_archive(data,Path(sys.argv[2]),"4babbdd82d65b877cf62177244bf20452f51015c",tree="inputs/current/")
        print("Verified run 47664586710, artifact 15994531995, SHA256",sha(data))
    else:
        unpack(Path(sys.argv[1]),Path(sys.argv[2]))
