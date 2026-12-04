"""Split the frozen BD-01 tree into Lean-checkable subtrees.

A generated term supplies the next offset, a pool, or an ordering as a witness.
Lean evaluates every complete leaf fragment and checks every cut and join in the
longer fragments against the same deterministic replay functions.
"""
from argparse import ArgumentParser
from dataclasses import dataclass
from hashlib import sha256
from pathlib import Path
import json
import re

parser = ArgumentParser()
parser.add_argument("leaf_limit", type=int, nargs="?", default=120)
parser.add_argument("--fragment", help="expand one failed singleton proof into smaller fragments")
args = parser.parse_args()

case = "BD01"
work = Path(__file__).resolve().parent
src = work / case
path = work / "wide-bd01"
path.mkdir(exist_ok=True)
cfg = json.loads((src / "inputs.json").read_bytes())
size, length, stride, k = [cfg[p] for p in ("vertices", "tree_bytes", "stride", "target")]
raw = (src / "ranked.bin").read_bytes()
rows = tuple(int.from_bytes(raw[i:i+stride], "little") for i in range(0, len(raw), stride))
tree = (src / "tree.bin").read_bytes()
assert len(rows) == size and len(tree) == length
if sha256(tree).hexdigest() != cfg["tree_sha256"] or sha256(raw).hexdigest() != cfg["ranked_sha256"]:
    raise ValueError("BD01 input bytes do not match the frozen manifest")
leaf_limit = args.leaf_limit

def order(pool, target):
    groups = []
    while pool:
        available = pool
        group = []
        while available:
            low = available & -available
            vertex = low.bit_length() - 1
            group.append(vertex)
            available &= ~(low | rows[vertex])
            pool ^= low
        groups.append(group)
    return [v for group in reversed(groups[target-1:]) for v in reversed(group)]

@dataclass(slots=True)
class Node:
    pool: int
    need: int
    start: int
    stop: int
    children: list
    remaining: int

def parse(pool, need, start):
    if start >= len(tree) or need == 0:
        raise ValueError(f"missing subtree at byte {start}")
    tag = tree[start]
    final = start + 1
    if pool.bit_count() < need:
        if tag != 0:
            raise ValueError(f"wrong cardinality tag at byte {start}")
        return Node(pool, need, start, final, [], pool)
    if tag != 1 or need == 1:
        raise ValueError(f"wrong branch tag at byte {start}")
    current = pool
    children = []
    for v in order(pool, need):
        child = parse(current & rows[v], need - 1, final)
        final = child.stop
        children.append((v, child))
        current ^= 1 << v
    return Node(pool, need, start, final, children if final-start > leaf_limit else [], current)

if args.fragment:
    if not re.fullmatch(r"BD01Leaf[A-Za-z0-9]+", args.fragment):
        parser.error("invalid singleton proof module")
    source = (path / (args.fragment + ".lean")).read_text(encoding="utf-8")
    pattern = rf"^theorem frozenNode\d+ : node row 15 {size} tagAt (\d+) (0x[0-9a-f]+) (\d+) = some (\d+) :="
    matches = re.findall(pattern, source, re.M)
    if len(matches) != 1:
        parser.error("fragment source must contain exactly one concrete node theorem")
    need, pool, start, stop = matches[0]
    root = parse(int(pool, 16), int(need), int(start))
    if root.stop != int(stop) or not root.children:
        parser.error("the frozen fragment did not split at this leaf limit")
else:
    root = parse((1 << size) - 1, k, 0)
    assert root.stop == len(tree)
leaf_count = 0
split_count = 0
namespace = "BinaryDeletion.Frozen.BD01.Raw"
units = []
def theorem_name(n):
    return f"frozenNode{n.start}"
def cond(n):
    return f"node row 15 {size} tagAt {n.need} {hex(n.pool)} {n.start} = some {n.stop}"
def put(name, imports, pieces, phase):
    body = "".join(f"import {m}\n" for m in dict.fromkeys(["FrozenWide", "BD01Ranked", *imports]))
    body += f"""
open BinaryDeletion.CliqueSearch BinaryDeletion.FrozenWide
namespace {namespace}
set_option maxRecDepth 130000
set_option maxHeartbeats 0
set_option exponentiation.threshold 32768
"""
    body += "\n".join(pieces) + f"\nend {namespace}\n"
    (path / (name + ".lean")).write_text(body, encoding="utf-8", newline="\n")
    units.append((name, list(dict.fromkeys(imports)), phase))

def all_leaves(n):
    if not n.children:
        yield n
    else:
        for _, child in n.children:
            yield from all_leaves(child)

mapping = {}
# Keep each root branch independent, including short branches that are leaves.
groups = [root] if args.fragment else [child for _, child in root.children]
for group in groups:
    leaves = list(all_leaves(group))
    leaf_count += len(leaves)
    for first in range(0, len(leaves), 20):
        subset = leaves[first:first+20]
        prefix = f"BD01LeafRepair{root.start}x" if args.fragment else "BD01Leaf"
        mod = f"{prefix}{subset[0].start:07}"
        for leaf in subset:
            mapping[leaf.start] = mod
        put(mod, [], [f"theorem {theorem_name(leaf)} : {cond(leaf)} := by decide +kernel"
                      for leaf in subset], "leaf")

def balanced(op, terms):
    if len(terms) == 1:
        return terms[0]
    mid = len(terms)//2
    return f"({op} {balanced(op,terms[:mid])} {balanced(op,terms[mid:])})"

def assemble(n):
    global split_count
    if not n.children:
        return mapping[n.start]
    split_count += 1
    child_modules = [assemble(child) for _, child in n.children]
    tag = f"bd01At{n.start}"
    todo = hex(n.pool ^ n.remaining)
    child = f"(node row 15 {size} tagAt {n.need-1})"
    certs = []
    pool = n.pool
    for a in range(0,len(n.children),18):
        b = min(a+18,len(n.children))
        group = n.children[a:b]
        before = pool
        after = pool
        xs = [v for v, _ in group]
        for v in xs:
            after ^= 1<<v
        begin,end = group[0][1].start,group[-1][1].stop
        part_name = tag+f"Part{a}"
        branch_name = part_name+"Order"
        step_name = part_name+"Walk"
        lines=[f"def {branch_name} : List Nat := {xs}",
            f"theorem {step_name} : walk row {child} {branch_name} {hex(before)} {begin} = some ({hex(after)}, {end}) := by"]
        for v, ch in group:
            pool ^= 1 << v
            lines.extend([f"  apply walk_step (childPool := {hex(ch.pool)}) (remaining := {hex(pool)}) (next := {ch.stop})",
                "  · decide +kernel", "  · decide +kernel", f"  · exact {theorem_name(ch)}"])
        lines.append("  rfl")
        put(part_name, child_modules[a:b], lines, "join")
        certs.append((part_name,branch_name,step_name))
    assert pool == n.remaining
    mod = "BD01Subtree" + str(n.start)
    names,lsts,steps=zip(*certs)
    branches=[v for v,_ in n.children]
    code=f"""
def {tag}Expected : List Nat := {branches}
def {tag}WalkOrder : List Nat := {balanced("List.append",lsts)}

theorem {tag}Walk : walk row {child} {tag}Expected {hex(n.pool)} {n.start+1} =
    some ({hex(n.remaining)}, {n.stop}) := by
  have he : {tag}WalkOrder = {tag}Expected := by decide +kernel
  rw [← he]
  exact {balanced("walk_join",steps)}

theorem {theorem_name(n)} : {cond(n)} :=
  branch_of_walk (by decide +kernel) (by decide) (by decide +kernel)
    (todo := {todo}) (by decide +kernel) (by decide +kernel) {tag}Walk (by decide +kernel)
"""
    put(mod, names, [code], "join")
    return mod
last = assemble(root)
if args.fragment:
    (path / (args.fragment + ".repair.json")).write_text(
        json.dumps({"entries": units, "last": last}, indent=2)+"\n", encoding="utf-8"
    )
    print(f"BD01 fragment {root.start}..{root.stop}: {len(units)} modules", flush=True)
    raise SystemExit(0)

put("BD01ReplayPartitioned", [last], [f"""
private theorem rootPower : (2 ^ {size} - 1 : Nat) = {hex(root.pool)} := by decide +kernel

theorem consumes : replayFile row 15 {size} tree.data {k} = some {length} := by
  unfold replayFile
  have e : (fun i => tree.data[i]?) = tagAt := funext tagAt_eq
  rw [e, show tree.data.size = {length} from treeSize]
  simp [replay, rootPower, {theorem_name(root)}]

#print axioms consumes
#check consumes
"""], "final")
manifest = {"entries": units,"leaves":leaf_count,"split_nodes":split_count,"candidate_sha256":cfg["ball_sha256"],
            "tree_sha256":cfg["tree_sha256"],"leaf_limit":leaf_limit}
manifest["root_branches"] = [
    {"target": f"BD01Subtree{n.start}" if n.children else mapping[n.start],
     "vertex": v, "start": n.start, "end": n.stop}
    for v, n in root.children
]
(path / "build.json").write_text(json.dumps(manifest, indent=2)+"\n",encoding="utf-8")
print("BD01 partition manifest",len(units),"modules",leaf_count,"leaf checks",split_count,
      "expanded nodes",len(tree),"bytes",flush=True)
