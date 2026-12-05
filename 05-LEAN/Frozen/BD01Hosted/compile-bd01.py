"""Compile the BD-01 proof DAG locally and resume from successful modules."""
from argparse import ArgumentParser
from collections import defaultdict, deque
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
from pathlib import Path
import json
import os
import re
from shutil import which
import subprocess
import sys
from threading import Semaphore
from time import monotonic
from bd01_sources import joined_manifest, merged_source, prerequisites, with_balanced_evaluator

parser = ArgumentParser()
parser.add_argument("--workers", type=int, default=1)
parser.add_argument("--limit", type=int)
parser.add_argument("--memory", type=int, default=2600, help="Lean memory limit in MiB")
parser.add_argument("--singleton-memory", type=int, default=3400,
                    help="Lean memory limit for one retry of an unsplittable leaf")
parser.add_argument("--balanced", action="store_true", help="use the equivalent binary-search evaluator for leaves")
parser.add_argument("--join-target", help="build one join and its dependencies after its leaves pass")
parser.add_argument("--targets-file", type=Path, help="compile the closure of the assigned proof roots")
parser.add_argument("--priority-target", help="prioritize a join and its prerequisites during the normal build")
parser.add_argument("--leaf-node-budget", type=int, default=0,
                    help="split batches above this many nodes before invoking Lean")
parser.add_argument("--checkpoint-leaves", type=int, default=0,
                    help="build the priority target and return 75 at a leaf-batch checkpoint")
parser.add_argument("--retry-leaf", help="retry one existing leaf module and its subdivisions")
args = parser.parse_args()
if args.checkpoint_leaves < 0 or (args.checkpoint_leaves and not args.priority_target):
    parser.error("--checkpoint-leaves requires a positive count and --priority-target")
work = Path(__file__).resolve().parent
root = work / "wide-bd01"
out = work / "logs/BD01-partition"
out.mkdir(parents=True, exist_ok=True)
tool = which("lean")
if not tool:
    parser.error("run under the pinned lake env")
search = [str(root), str(work), *filter(None, os.environ.get("LEAN_PATH", "").split(os.pathsep))]
env = dict(os.environ, LEAN_PATH=os.pathsep.join(search))
entries = json.loads((root/"build.json").read_text(encoding="utf-8"))["entries"]
modules = joined_manifest(root, entries)
priority = set()
if args.join_target and args.priority_target:
    parser.error("--join-target and --priority-target are mutually exclusive")
target = args.join_target or args.priority_target
if target:
    if target not in modules or modules[target][1] != "join":
        parser.error("the target must name a join in the build manifest")
    priority = prerequisites(modules, target)
    if args.join_target:
        for name in sorted(priority):
            if modules[name][1] == "leaf" and not (root / (name + ".olean")).is_file():
                parser.error(f"join prerequisite {name} has not been compiled")
if args.targets_file:
    targets = args.targets_file.read_text(encoding="utf-8").splitlines()
    if not targets or len(targets) != len(set(targets)) or set(targets)-modules.keys():
        parser.error("targets file must name distinct proof modules from the manifest")
    reachable = set().union(*(prerequisites(modules, name) for name in targets))
else:
    reachable = priority if args.join_target or args.checkpoint_leaves else prerequisites(modules, "BD01ReplayPartitioned")
selected = {name: set(deps) for name, (deps, _) in modules.items() if name in reachable}
done = {name for name in selected if (root/(name+".olean")).is_file()}
pending = {name: deps-done for name,deps in selected.items() if name not in done}
dependents = defaultdict(list)
for name, dependencies in pending.items():
    for dep in dependencies:
        dependents[dep].append(name)
ready = deque(name for name, dependencies in pending.items() if not dependencies and name not in priority)
priority_ready = deque(name for name, dependencies in pending.items() if not dependencies and name in priority)
if target:
    print(f"BD01 priority={target} pending_prerequisites={len(priority & pending.keys())}", flush=True)
limit = args.limit if args.limit is not None else len(pending)
large_retry = Semaphore(1)
node_interval = re.compile(r"^theorem frozenNode\d+ : .* (\d+) = some (\d+) :=")

def select_evaluator(name):
    if not args.balanced or not name.startswith(("BD01Leaf", "BD01Subtree")):
        return
    source = root / (name + ".lean")
    text = source.read_text(encoding="utf-8")
    replacement = with_balanced_evaluator(name, text)
    if replacement == text:
        return
    backup = root / (name + ".before-balanced")
    if not backup.exists():
        backup.write_text(text, encoding="utf-8")
    source.write_text(replacement, encoding="utf-8")

def call_lean(name, memory=None):
    select_evaluator(name)
    start = monotonic()
    log = out/(name+".log")
    memory = args.memory if memory is None else memory
    with log.open("wb") as f:
        try:
            result = subprocess.run([tool, "-j1", "-s65536", "-M", str(memory),
                                     "-o", name+".olean", name+".lean"],
                                    stdout=f, stderr=subprocess.STDOUT,
                                    cwd=root, env=env, timeout=480)
            status = result.returncode
        except subprocess.TimeoutExpired:
            status = 124
    print(f"{name} exit={status} elapsed_s={monotonic()-start:.1f}",flush=True)
    return status

def expand_fragment(name, source, text):
    interval = next((match for line in text.splitlines() if (match := node_interval.match(line))), None)
    if not interval or int(interval[2]) - int(interval[1]) <= 12:
        return 1
    result = subprocess.run([sys.executable, "-B", str(work / "partition-bd01.py"),
                             "12", "--fragment", name], env=env)
    if result.returncode:
        return result.returncode
    plan=(root / (name + ".repair.json")).read_text(encoding="utf-8")
    repair=json.loads(plan)
    join_modules = []
    for piece, _, phase in repair["entries"]:
        if (root / (piece + ".olean")).is_file():
            continue
        if phase == "join":
            join_modules.append(piece)
            continue
        result=build(piece)
        if result:
            return result
    entry=repair["last"]
    if 2 <= len(join_modules) <= 24 and entry in join_modules:
        aggregate=f"BD01MergedRepair{interval[1]}"
        (root / (aggregate + ".lean")).write_text(merged_source(root, join_modules), encoding="utf-8")
        if call_lean(aggregate) == 0:
            entry=aggregate
            print(f"{name} combined_repair_joins={len(join_modules)}", flush=True)
            join_modules=[]
    for piece in join_modules:
        result=build(piece)
        if result:
            return result
    backup=root / (name + ".before-repair")
    if not backup.exists():
        backup.write_text(text, encoding="utf-8")
    source.write_text(f"import {entry}\n", encoding="utf-8")
    result=call_lean(name)
    if result:
        source.write_text(text, encoding="utf-8")
    return result

def split_batch(name, source, text, theorems):
    header=text.split(theorems[0],1)[0]
    half=len(theorems)//2
    parts=[]
    for code, fragment in enumerate((theorems[:half],theorems[half:])):
        sub=name+f"Half{code}"
        parts.append(sub)
        dest=root/(sub+".lean")
        if not dest.exists():
            dest.write_text(header+"\n".join(fragment)+"\nend BinaryDeletion.Frozen.BD01.Raw\n",encoding="utf-8")
        if not (root/(sub+".olean")).exists():
            substatus=build(sub)
            if substatus:
                return substatus
    # Retain the original source for a reproducible receipt, while letting its
    # import name denote exactly the same checked declarations.
    backup=root/(name+".unsplit")
    if not backup.exists():
        backup.write_text(text,encoding="utf-8")
    source.write_text("".join(f"import {part}\n" for part in parts),encoding="utf-8")
    return call_lean(name)

def build(name):
    if (root / (name + ".olean")).is_file():
        return 0
    if not name.startswith("BD01Leaf"):
        return call_lean(name)
    select_evaluator(name)
    source=root / (name + ".lean")
    text=source.read_text(encoding="utf-8")
    theorems=[line for line in text.splitlines() if line.startswith("theorem frozenNode")]
    if len(theorems) >= 2 and (root / (name + "Half0.lean")).is_file():
        return split_batch(name, source, text, theorems)
    if len(theorems) >= 2 and args.leaf_node_budget:
        intervals = [node_interval.match(line) for line in theorems]
        if all(intervals):
            nodes = sum(int(match[2]) - int(match[1]) for match in intervals)
            if nodes > args.leaf_node_budget:
                print(f"{name} presplit nodes={nodes} budget={args.leaf_node_budget}", flush=True)
                return split_batch(name, source, text, theorems)
    result=call_lean(name)
    if not result:
        return 0
    if len(theorems) >= 2:
        return split_batch(name, source, text, theorems)
    log=out / (name + ".log")
    if len(theorems) == 1 and result in (124, -6, -9, -11, 0xC0000409):
        return expand_fragment(name, source, text)
    if (len(theorems) == 1 and args.singleton_memory > args.memory
            and b"excessive memory consumption" in log.read_bytes()):
        memory_log=out / (name + ".memory-limit.log")
        if not memory_log.exists():
            memory_log.write_bytes(log.read_bytes())
        interval=node_interval.match(theorems[0])
        if interval and int(interval[2]) - int(interval[1]) >= 85:
            return expand_fragment(name, source, text)
        with large_retry:
            result=call_lean(name, args.singleton_memory)
        if result and (result in (124, -6, -9, -11, 0xC0000409)
                       or b"excessive memory consumption" in log.read_bytes()):
            return expand_fragment(name, source, text)
    return result

if args.retry_leaf:
    name=args.retry_leaf
    source=root / (name + ".lean")
    if not re.fullmatch(r"BD01Leaf\d+(?:Half[01])*", name) or not source.is_file():
        parser.error("--retry-leaf must name an existing BD01 leaf module")
    log=out / (name + ".log")
    memory_log=out / (name + ".memory-limit.log")
    if (not (root / (name + ".olean")).exists() and memory_log.is_file() and log.is_file()
            and b"excessive memory consumption" in log.read_bytes()):
        raise SystemExit(expand_fragment(name, source, source.read_text(encoding="utf-8")))
    raise SystemExit(build(name))

n_pass,n_fail=0,0
attempts=0
leaf_batches=0
running={}

def can_submit():
    return ((ready or priority_ready) and attempts<limit
            and (not args.checkpoint_leaves or leaf_batches<args.checkpoint_leaves))

with ThreadPoolExecutor(max_workers=args.workers) as pool:
    while running or can_submit():
        while can_submit() and len(running)<args.workers:
            name=(priority_ready or ready).popleft()
            running[pool.submit(build,name)]=name
            attempts+=1
        completed,_=wait(running,return_when=FIRST_COMPLETED)
        for future in completed:
            name=running.pop(future)
            exit_code=future.result()
            if exit_code:
                n_fail+=1
                continue
            n_pass+=1
            leaf_batches+=int(modules[name][1]=="leaf")
            pending.pop(name)
            for consumer in dependents[name]:
                pending[consumer].remove(name)
                if not pending[consumer]:
                    (priority_ready if consumer in priority else ready).append(consumer)
print(f"BD01 previously passed={len(done)} this run passed={n_pass} failed={n_fail} pending={len(pending)}")
if args.checkpoint_leaves and leaf_batches >= args.checkpoint_leaves and pending and not n_fail:
    print(f"BD01 checkpoint: {leaf_batches} additional leaf batches checked", flush=True)
    raise SystemExit(75)
raise SystemExit(int(n_fail != 0 or (args.limit is None and bool(pending))))
