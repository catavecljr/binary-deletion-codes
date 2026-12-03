"""Replay generated Lean certificate modules with bounded parallelism."""

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from hashlib import file_digest
import json
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory


ROOT = Path(__file__).resolve().parents[1] / "source/Lean-Formalization"
PREFIX = "BinaryDeletionFormalization"
STANDARD_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}


def digest(path):
    with path.open("rb") as data:
        return file_digest(data, "sha256").hexdigest()


def module_name(path):
    return ".".join(path.relative_to(ROOT).with_suffix("").parts)


def build(source, artifacts, bundle):
    name = module_name(source)
    output = bundle / source.relative_to(ROOT).with_suffix(".olean")
    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix="bd01-lean-") as temp:
        setup = Path(temp) / "module.json"
        setup.write_text(json.dumps({
            "name": name, "isModule": True, "plugins": [], "dynlibs": [], "options": {},
            "importArts": {key: [[str(value)], []] for key, value in artifacts.items()},
        }), encoding="utf-8")
        result = subprocess.run(
            ["lean", "--threads=1", "--setup", str(setup), "-o", str(output), str(source.relative_to(ROOT))],
            cwd=ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace",
        )
    if result.returncode or "uses 'sorry'" in result.stdout + result.stderr:
        raise RuntimeError(f"{name} failed:\n{result.stdout}{result.stderr}")
    for level in ("server", "private"):
        output.with_suffix(f".olean.{level}").unlink()
    return output, {"source_sha256": digest(source), "olean_sha256": digest(output)}


def chain(sources, bundle):
    available, verified = {}, {}
    for source in sources:
        name = module_name(source)
        available[name], verified[name] = build(source, available, bundle)
        print(f"Verified {name}", flush=True)
    return verified


def verify_shard(args):
    module_dir = ROOT / PREFIX
    if args.kind == "tables":
        files = sorted((module_dir / "TableProofs").glob("*.lean"))
        tasks = [[path] for i, path in enumerate(files) if i % args.shards == args.shard]
    else:
        directory = module_dir / "SearchProofs"
        tasks = []
        for path in sorted(directory.glob("Block*.lean")):
            label = path.stem[5:]
            if int(label) % args.shards == args.shard:
                tasks.append(sorted(directory.glob(f"Part{label}_*.lean")) + [path])
    if not tasks:
        raise ValueError("No generated proof modules for this shard")
    results = {}
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        for future in as_completed(pool.submit(chain, paths, args.bundle) for paths in tasks):
            results.update(future.result())
    target = args.bundle / f"{args.kind}-{args.shard:02d}.json"
    target.write_text(json.dumps(results, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"Verified {len(results)} modules in {target.name}")


def audit(bundle):
    records = {}
    for manifest in sorted(bundle.glob("*.json")):
        items = json.loads(manifest.read_text(encoding="utf-8"))
        if records.keys() & items.keys():
            raise ValueError(f"Duplicate modules in {manifest.name}")
        records.update(items)
    artifacts = {}
    for name, metadata in records.items():
        output = bundle.joinpath(*name.split(".")).with_suffix(".olean")
        if digest(output) != metadata["olean_sha256"]:
            raise ValueError(f"Artifact hash mismatch for {name}")
        artifacts[name] = output
    module_dir = ROOT / PREFIX
    with TemporaryDirectory(prefix="bd01-audit-") as temp:
        temp = Path(temp)
        for module in ("BD01ModelChecked", "BD01SearchChecked", "BD01Exact"):
            name = f"{PREFIX}.{module}"
            artifacts[name], _ = build(module_dir / f"{module}.lean", artifacts, temp)
        setup = temp / "audit.json"
        setup.write_text(json.dumps({
            "name": "BD01FinalAxiomAudit", "isModule": True, "plugins": [], "dynlibs": [], "options": {},
            "importArts": {key: [[str(value)], []] for key, value in artifacts.items()},
        }), encoding="utf-8")
        proc = subprocess.run(["lean", "--setup", str(setup), "BD01FinalAxiomAudit.lean"],
                              cwd=ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace")
        print(proc.stdout, end="")
        print(proc.stderr, end="")
        proc.check_returncode()
        audited = re.findall(r"'([^']+)' depends on axioms: \[([^\]]*)\]", proc.stdout)
        exact = {"BinaryDeletion.BD01.exactOptimum", "BinaryDeletion.BD01.maxCodeSize_12_3"}
        if not exact.issubset(name for name, _ in audited):
            raise ValueError("Missing exact optimum axiom audit")
        for name, axioms in audited:
            if set(axioms.split(", ")) - STANDARD_AXIOMS:
                raise ValueError(f"Unexpected axiom in {name}: {axioms}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("kind", choices=("tables", "search", "audit"))
    parser.add_argument("--bundle", type=Path, required=True)
    parser.add_argument("--shard", type=int, default=0)
    parser.add_argument("--shards", type=int, default=1)
    parser.add_argument("--workers", type=int, default=2)
    args = parser.parse_args()
    if not 0 <= args.shard < args.shards:
        parser.error("Shard must be in [0, shards)")
    args.bundle = args.bundle.resolve()
    if args.kind == "audit":
        audit(args.bundle)
    else:
        verify_shard(args)
