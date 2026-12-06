"""Export raw rank masks for a word-order checker. No submask dominance reduction."""
import argparse
import hashlib
import json
from collections import defaultdict
from pathlib import Path

from pack_catalog import load_shards


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--catalog-dir",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--extra",type=int,default=1)
    p.add_argument("--types",nargs="+")
    args=p.parse_args()
    files=defaultdict(list)
    for path in args.catalog_dir.glob("*.tsv.json"):
        d=json.loads(path.read_text(encoding="ascii"))
        files[d["type"],d["extra"],d["parts"]].append(path)
    types=sorted(set(args.types or [k for k,e,n in files]))
    if not types:
        p.error("no catalogue types")
    summary={}
    with args.out.open("w",encoding="ascii",newline="\n") as f:
        print("rank-box-catalog-v1",file=f)
        for k in types:
            choices=sorted((e,n) for t,e,n in files if t==k and e>=args.extra and len(files[t,e,n])==n)
            if not choices:
                raise ValueError(f"missing complete {k} catalogue at extra >= {args.extra}")
            e,n=choices[0]
            paths=files[k,e,n]
            raw=load_shards(paths,k,e)
            cap=json.loads(paths[0].read_text(encoding="ascii"))["cap"]
            print(k,cap,len(raw),file=f)
            for mask in sorted(raw):
                print(f"{mask:016x}",file=f)
            summary[k]=dict(cap=cap,masks=len(raw),parts=n)
        print("end",file=f)
    digest=hashlib.sha256()
    with args.out.open("rb") as f:
        while s:=f.read(1024*1024):
            digest.update(s)
    print(json.dumps(dict(types=summary,sha256=digest.hexdigest())))


if __name__=="__main__":
    main()
