"""Build kernel proofs of adjacent comparisons on the frozen BD-04 row table."""

import argparse
import os
from pathlib import Path
import shutil
import subprocess
import time

from generate_coverage import ROOT, combine, emit


def generate(folder):
    predicate = "rowOrder"
    limit = 9437
    width = 64
    block_size = 8 * width
    shared = "FrozenBD04OrderPredicate"
    emit(folder, shared, ["FrozenBD04Inputs", "BinaryDeletionFormalization.FrozenCoverage"],
         "def rowOrderPredicate (i : Nat) : Bool := decide (ballAt i < ballAt (i + 1))")
    modules = []
    leaves = []
    for block in range(0, limit, block_size):
        block_name = f"FrozenBD04OrderBlock{block:05d}"
        body = []
        for start in range(block, min(block + block_size, limit), width):
            count = min(width, limit - start)
            theorem = f"rowOrderAt{start}"
            body.append(f"theorem {theorem} : Span rowOrderPredicate {start} {count} := by\n"
                        "  apply span_of_check\n  decide +kernel")
            leaves.append((start, count, theorem))
        emit(folder, block_name, [shared], "\n\n".join(body))
        modules.append(block_name)
    joins, final = combine(predicate, leaves)
    joins.append(f"theorem frozenOrderSteps : Span rowOrderPredicate 0 {limit} := {final}")
    emit(folder, "FrozenBD04OrderWindows", modules, "\n\n".join(joins))
    return [shared, *modules, "FrozenBD04OrderWindows"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="hosted directory containing FrozenBD04Inputs.olean")
    parser.add_argument("--emit-only", action="store_true", help="generate the small proof sources only")
    args = parser.parse_args()
    out = args.directory.resolve()
    if out == ROOT or ROOT in out.parents:
        parser.error("write these generated modules outside the checkout")
    out.mkdir(parents=True, exist_ok=True)
    modules = generate(out)
    print("Frozen adjacent comparisons=9437 windows=148 block_modules=19", flush=True)
    if args.emit_only:
        return
    if not (out / "FrozenBD04Inputs.olean").is_file():
        parser.error("compile the reference input module first")
    env = os.environ.copy()
    env["LEAN_PATH"] = os.pathsep.join((str(out), env["LEAN_PATH"]))
    for entry in ("FrozenInputOrder", "FrozenDecodeBinding"):
        shutil.copyfile(Path(__file__).with_name(entry + ".lean"), out / (entry + ".lean"))
        modules.append(entry)
    for name in modules:
        cmd = ["lean", "--threads=1", "-o", name + ".olean", name + ".lean"]
        print("$", " ".join(cmd), flush=True)
        started = time.monotonic()
        checked = subprocess.run(cmd, cwd=out, env=env)
        print(f"exit={checked.returncode} elapsed_s={time.monotonic()-started:.2f}", flush=True)
        checked.check_returncode()


if __name__ == "__main__":
    main()
