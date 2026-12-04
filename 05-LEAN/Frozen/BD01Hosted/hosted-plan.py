"""Assign the disjoint root proofs to reproducible Linux runner groups."""
from argparse import ArgumentParser
from hashlib import sha256
import json
from pathlib import Path

from bd01_sources import prerequisites

root = Path(__file__).resolve().parent


def main():
    parser = ArgumentParser()
    parser.add_argument("--shards", type=int, default=96)
    args = parser.parse_args()
    doc = json.loads((root / "wide-bd01/build.json").read_bytes())
    cfg = json.loads((root / "BD01/inputs.json").read_bytes())
    for filename, field in (("balls.bin", "ball_sha256"), ("tree.bin", "tree_sha256")):
        if sha256((root / "BD01" / filename).read_bytes()).hexdigest() != cfg[field]:
            raise ValueError(f"{filename} does not match the frozen input")
    modules = {name: (dependencies, kind) for name, dependencies, kind in doc["entries"]}
    branches = doc["root_branches"]
    frozen = [tuple(map(int, line.split()))
              for line in (root / "BD01/root-intervals.txt").read_text().splitlines()]
    actual = [(b["vertex"], b["start"], b["end"]) for b in branches]
    if actual != frozen or actual[-1][2] != cfg["tree_bytes"]:
        raise ValueError("generated root intervals differ from the frozen receipt")
    all_units = set()
    weights = {}
    for branch in branches:
        name = branch["target"]
        units = prerequisites(modules, name)
        if all_units.intersection(units):
            raise ValueError(f"root {name} shares its compiled proof sources")
        all_units.update(units)
        weights[name] = branch["end"] - branch["start"]
    plan = root / "plan"
    plan.mkdir(exist_ok=True)
    targets = [[] for _ in range(args.shards)]
    loads = [0] * args.shards
    # Schedule uncovered roots first at equal estimated load. The fresh replay
    # also rebuilds the earlier roots for the same-commit final receipt.
    for branch in sorted(branches, key=lambda b: (-weights[b["target"]], -b["start"])):
        name = branch["target"]
        shard = min(range(args.shards), key=lambda i: (loads[i], i))
        targets[shard].append(name)
        loads[shard] += weights[name]
    for i, names in enumerate(targets):
        (plan / f"shard-{i}.txt").write_text("\n".join(names) + "\n", encoding="utf-8")
    for i, expected in enumerate((60, 145, 280, 480)):
        name = min(weights, key=lambda n: (abs(weights[n]-expected), n))
        (plan / f"pilot-{i}.txt").write_text(name + "\n", encoding="utf-8")
    record = {"shards": args.shards, "root_branches": len(branches), "loads": loads,
              "tree_bytes": cfg["tree_bytes"], "tree_sha256": cfg["tree_sha256"],
              "branches": branches}
    (plan / "layout.json").write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
    print(f"{len(branches)} root branches and {len(all_units)} proof modules; "
          f"{args.shards} jobs; {min(loads)}..{max(loads)} bytes per job")


if __name__ == "__main__":
    main()
