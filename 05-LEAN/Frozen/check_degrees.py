"""Measure and prove the supplied BD-04 degrees by exact 64-bit block counting."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import os
from pathlib import Path
import subprocess
import time

from generate_coverage import ROOT, combine, emit


SIZE = 9438
PREDICATE_MODULE = "FrozenBD04DegreePredicate"


def generate(folder, sample):
    emit(folder, PREDICATE_MODULE,
         ["FrozenBD04GraphInputs", "BinaryDeletionFormalization.FrozenCoverage",
          "BinaryDeletionFormalization.FrozenDegree"],
         "def degreePredicate (i : Nat) : Bool :=\n"
         "  decide (degreeAtRank i = FrozenDegree.count9438 (rowAtRank i))")
    modules = []
    leaves = []
    # Keep at most eight rows in one decidable reduction. Each block becomes
    # its own object so the kernel releases row temporaries between modules.
    blocks = [(0, 1), (4719, 8), (9437, 1)] if sample else [
        (i, min(64, SIZE - i)) for i in range(0, SIZE, 64)]
    for first, length in blocks:
        module = f"FrozenBD04DegreeBlock{first:05d}"
        body = []
        for start in range(first, first + length, 8):
            count = min(8, first + length - start)
            theorem = f"degreeAt{start:05d}"
            body.append(f"theorem {theorem} : Span degreePredicate {start} {count} := by\n"
                        "  apply span_of_check\n  decide +kernel")
            leaves.append((start, count, theorem))
        if sample:
            body.append(f"theorem checkedDegreeAt{first} : "
                        f"FrozenGraphCertificate.checkDegree rowAtRank degreeAtRank {SIZE} {first} = true :=\n"
                        f"  FrozenDegree.checkDegree_of_count (of_decide_eq_true "
                        f"({leaves[-1][2]} {first} (by decide) (by decide)))")
            body += [f"#check checkedDegreeAt{first}", f"#print axioms checkedDegreeAt{first}"]
        emit(folder, module, [PREDICATE_MODULE], "\n\n".join(body))
        modules.append(module)
    if not sample:
        joins, root = combine("degree", leaves)
        joins.append(f"""theorem frozenDegrees (i : Nat) (hi : i < {SIZE}) :
    FrozenGraphCertificate.checkDegree rowAtRank degreeAtRank {SIZE} i = true :=
  FrozenDegree.checkDegree_of_count
    (of_decide_eq_true ({root} i (Nat.zero_le _) hi))

#check frozenDegrees
#print axioms frozenDegrees""")
        emit(folder, "FrozenBD04Degrees", modules, "\n\n".join(joins))
    return modules


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("directory", type=Path)
    p.add_argument("--mode", choices=("sample", "full"), required=True)
    p.add_argument("--emit-only", action="store_true", help="generate proof sources without Lean")
    args = p.parse_args()
    folder = args.directory.resolve()
    if folder == ROOT or ROOT in folder.parents:
        p.error("keep generated sources outside the checkout")
    folder.mkdir(parents=True, exist_ok=True)
    sample = args.mode == "sample"
    modules = generate(folder, sample)
    print(f"mode={args.mode} row_count={10 if sample else SIZE} block_modules={len(modules)}", flush=True)
    if args.emit_only:
        return
    if not (folder / "FrozenBD04GraphInputs.olean").is_file():
        p.error("compile the graph literals first")
    env = os.environ.copy()
    env["LEAN_PATH"] = os.pathsep.join((str(folder), env["LEAN_PATH"]))

    def compile_module(name):
        cmd = ["lean", "--threads=1", "-s", "131072", "-o", name+".olean", name+".lean"]
        print("$", " ".join(cmd), flush=True)
        start = time.monotonic()
        result = subprocess.run(cmd, cwd=folder, env=env, capture_output=True)
        output = result.stdout.decode() + result.stderr.decode()
        print(f"module={name} exit={result.returncode} elapsed_s={time.monotonic()-start:.3f}\n"
              f"{output}", flush=True)
        result.check_returncode()

    compile_module(PREDICATE_MODULE)
    if sample:
        for name in modules:
            compile_module(name)
    else:
        with ThreadPoolExecutor(max_workers=2) as pool:
            for i in range(0, len(modules), 2):
                list(pool.map(compile_module, modules[i:i+2]))
        compile_module("FrozenBD04Degrees")


if __name__ == "__main__":
    main()
