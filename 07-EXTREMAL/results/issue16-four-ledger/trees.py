"""Rebuild the three rooted partitions and replay the original certificates with integers."""
from pathlib import Path
import json
import subprocess
import sys
from zipfile import ZipFile
from replay import HERE,RESULTS,archive


def main(part):
    data=json.loads((HERE/"originals.json").read_bytes())
    near=RESULTS/"issue16-near-faces"
    if part=="inputs":
        with ZipFile(archive("near-faces",data["near-faces"])) as z:
            assert z.read("rebuilt-cores.txt")== (RESULTS/"issue16-four-remaining/extension-cores.txt").read_bytes()
            for name in ("faces.json","primary-21.txt","primary-22.txt","primary-23.txt"):
                assert (Path("evidence")/name).read_bytes()==z.read(name)
        return
    i=int(part)
    root=Path("evidence").resolve()
    source=Path("priors").resolve()
    for q in (21,22,23):
        name=f"near-trees-{q}-{i}"
        with ZipFile(archive(name,data[name])) as z:
            assert int(z.read("replay.exit.txt"))==0
            cwd=root/str(q); child=cwd/"evidence"
            child.mkdir(parents=True)
            (child/"trees.jsonl").write_bytes(z.read("trees.jsonl"))
            cmd=[sys.executable,"-B",str(near/"branch_certificates.py"),"replay",str(q),str(i),"16",str(source)]
            (cwd/"command.json").write_text(json.dumps(cmd)+"\n")
            with (cwd/"stdout").open("wb") as log,(cwd/"stderr").open("wb") as err:
                rc=subprocess.run(cmd,cwd=cwd,stdout=log,stderr=err).returncode
            (cwd/"exit.txt").write_text(str(rc)+"\n")
            assert rc==0,(name,(cwd/"stderr").read_text())
            assert json.loads((child/"verified.json").read_bytes())==json.loads(z.read("verified.json"))
            print((cwd/"stdout").read_text().strip())


if __name__=="__main__":main(sys.argv[1])
