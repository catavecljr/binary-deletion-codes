"""Prove each frozen row's degree from a checked, alternating run-length witness."""

import argparse
from pathlib import Path
import os
import shlex
import subprocess
import time

from generate_coverage import ROOT, combine, emit

SIZE = 9438
STRIDE = (SIZE + 7) // 8
BLOCK = 32
WINDOW = 4
PREDICATE = "FrozenBD04DegreePredicate"


def runs_of(bits, width):
    """Lengths from the low end, including an initial empty zero run when needed."""
    if not 0 <= bits < (1 << width):
        raise ValueError("out-of-range adjacency bits")
    pos = 0
    runs = []
    while bits:
        # Count trailing zeros, then trailing ones, without iterating over zero padding.
        zero = (bits & -bits).bit_length() - 1
        bits >>= zero
        one = ((bits + 1) & -(bits + 1)).bit_length() - 1
        runs.extend((zero, one))
        bits >>= one
        pos += zero + one
    if pos < width:
        runs.append(width-pos)
    return runs


def block_source(folder, rows, start, length, sample):
    name = f"FrozenBD04Degree{'Sample' if sample else 'Block'}{start:05d}"
    rows.seek(STRIDE * start)
    body, names = [], []
    for index in range(start, start + length):
        raw = rows.read(STRIDE)
        if len(raw) != STRIDE:
            raise ValueError(f"missing frozen row {index}")
        runs = runs_of(int.from_bytes(raw, "little"), SIZE)
        ident = f"runs{index}"
        names.append(ident)
        body.append(f"private def {ident} : List Nat := {runs}")
    body.extend([
        f"private def runsAt (i : Nat) : List Nat := "
        f"(#[{', '.join(names)}] : Array (List Nat))[i - {start}]?.getD []",
        f"private def acceptsAt (i : Nat) : Bool := "
        f"FrozenDegree.accepts {SIZE} (rowAtRank i) (degreeAtRank i) (runsAt i)",
    ])
    leaves = []
    for i in range(start, start + length, WINDOW):
        count = min(WINDOW, start + length - i)
        thm = f"degreeWindow{i:05d}"
        body.extend([
            f"theorem {thm} : Span degreePredicate {i} {count} := by",
            f"  have ok : Span acceptsAt {i} {count} := by",
            "    apply span_of_check",
            "    decide +kernel",
            "  intro j lo hi",
            "  exact FrozenDegree.degree_of_runs (ok j lo hi)",
        ])
        leaves.append((i, count, thm))
    joins, result = combine("degree", leaves)
    body.extend(joins)
    saved = f"degreeBlock{start:05d}"
    body.append(f"theorem {saved} : Span degreePredicate {start} {length} := {result}")
    if sample:
        body.extend([
            f"theorem checkedDegreeAt{start} : FrozenGraphCertificate.checkDegree "
            f"rowAtRank degreeAtRank {SIZE} {start} = true :=",
            f"  {saved} {start} (Nat.le_refl _) (by decide)",
            f"#check checkedDegreeAt{start}",
            f"#print axioms checkedDegreeAt{start}",
        ])
    emit(folder, name, [PREDICATE], "\n".join(body))
    return name, (start, length, saved)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("directory", type=Path)
    p.add_argument("--mode", choices=("sample", "full"), required=True)
    p.add_argument("--emit-only", action="store_true")
    args = p.parse_args()
    folder = args.directory.resolve()
    if folder == ROOT or ROOT in folder.parents:
        p.error("use a generated directory outside the checkout")
    binary = folder / "FrozenBD04OrderedRows.bin"
    if binary.stat().st_size != SIZE * STRIDE:
        raise ValueError("incomplete ordered graph input")
    sample = args.mode == "sample"
    emit(folder, PREDICATE, ["FrozenBD04GraphInputs", "BinaryDeletionFormalization.FrozenCoverage",
                             "BinaryDeletionFormalization.FrozenDegree"],
         f"def degreePredicate (i : Nat) : Bool := "
         f"FrozenGraphCertificate.checkDegree rowAtRank degreeAtRank {SIZE} i")
    env = os.environ.copy()
    env["LEAN_PATH"] = os.pathsep.join((str(folder), env.get("LEAN_PATH", "")))

    def compile_one(name):
        if args.emit_only:
            return
        # Check only a few rows per reduction, one process at a time. Keep partial progress
        # visible in the hosted runner console when a machine disappears before upload.
        cmd = ["timeout", "-k", "10s", "5m", "/usr/bin/time",
               "-f", "elapsed_s=%e max_rss_kb=%M", "lean", "--threads=1",
               "-M", "3500", "-s", "32768", "-o", name + ".olean", name + ".lean"]
        print("$", shlex.join(cmd), flush=True)
        start = time.monotonic()
        rc = subprocess.run(cmd, cwd=folder, env=env).returncode
        print(f"module={name} exit={rc} elapsed_s={time.monotonic()-start:.3f}", flush=True)
        if rc:
            raise SystemExit(rc)

    blocks = [(0, 1), (SIZE // 2, 1), (SIZE - 1, 1)] if sample else [
        (i, min(BLOCK, SIZE-i)) for i in range(0, SIZE, BLOCK)]
    compile_one(PREDICATE)
    modules, leaves = [], []
    with binary.open("rb") as rows:
        for first, length in blocks:
            name, leaf = block_source(folder, rows, first, length, sample)
            compile_one(name)
            modules.append(name)
            leaves.append(leaf)
    if not sample:
        joins, result = combine("degree", leaves)
        joins.append(f"""theorem frozenDegrees (i : Nat) (hi : i < {SIZE}) :
    FrozenGraphCertificate.checkDegree rowAtRank degreeAtRank {SIZE} i = true :=
  {result} i (Nat.zero_le _) hi

#check frozenDegrees
#print axioms frozenDegrees""")
        final = "FrozenBD04Degrees"
        emit(folder, final, modules, "\n\n".join(joins))
        compile_one(final)
    print(f"mode={args.mode} rows={sum(n for _,n in blocks)} blocks={len(blocks)}", flush=True)


if __name__ == "__main__":
    main()
