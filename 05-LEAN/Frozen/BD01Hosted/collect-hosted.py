"""Collect only the disjoint proof objects produced by this run's shards."""
import json
from pathlib import Path
import re
import subprocess
import sys

root = Path(__file__).resolve().parent
incoming = Path(sys.argv[1]).resolve()
layout = json.loads((root / "plan/layout.json").read_bytes())
wide = root / "wide-bd01"
names = set()
for i in range(layout["shards"]):
    package = incoming / f"bd01-objects-{i}" / "objects.tar.zst"
    members = subprocess.check_output(["tar", "--zstd", "-tf", str(package)], text=True).splitlines()
    if not members or len(members) != len(set(members)):
        raise ValueError(f"invalid object list in shard {i}")
    if any(not re.fullmatch(r"[A-Za-z0-9_]+\.olean", name) for name in members):
        raise ValueError(f"invalid proof object path in shard {i}")
    required = {f"{name}.olean" for name in (root / f"plan/shard-{i}.txt").read_text().splitlines()}
    if not required.issubset(members) or names.intersection(members):
        raise ValueError(f"incomplete or overlapping shard {i}")
    names.update(members)
    subprocess.run(["tar", "--zstd", "-xf", str(package), "-C", str(wide)], check=True)
print(f"Admitted {len(names)} objects from {layout['shards']} disjoint shards.")
