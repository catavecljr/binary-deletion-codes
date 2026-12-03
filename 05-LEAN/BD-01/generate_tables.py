
"""Reproduce BD-01's input tables. The Lean model checks the resulting data."""
import argparse
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]
MODULES = ROOT / "05-LEAN/source/Lean-Formalization/BinaryDeletionFormalization"
SUBMITTED = ROOT / "03-VERIFIER/original/DC/source/submitted_verify_deletion_optima.py"


def input_tables():
    spec = spec_from_file_location("submitted_verifier", SUBMITTED)
    verifier = module_from_spec(spec)
    spec.loader.exec_module(verifier)
    all_balls = verifier.deletion_balls(12, 9)
    extremes = 1 | (1 << 511)
    words_by_ball = {ball: word for word, ball in enumerate(all_balls)
                     if (ball & extremes) == 0}
    balls = sorted(words_by_ball)
    assert len(balls) == 3498
    original_rows = verifier.compatible_neighbors(balls, 512)
    order = sorted(range(len(balls)), key=lambda i: original_rows[i].bit_count(),
                   reverse=True)[::-1]
    balls = [balls[i] for i in order]
    rows = verifier.compatible_neighbors(balls, 512)
    words = [words_by_ball[ball] for ball in balls]
    ranks = [len(balls)] * 4096
    owners = [0] * 512
    for i, word in enumerate(words):
        ranks[word] = i
        for output in verifier.set_bits(balls[i]):
            owners[output] |= 1 << i
    return {"wordTable": words, "rankTable": ranks, "ballTable": balls,
            "ownerTable": owners, "edgeTable": rows}


def tree(values):
    if not values:
        return ".leaf 0"
    if len(values) == 1:
        return f".leaf {values[0]}"
    return f".node ({tree(values[::2])})\n ({tree(values[1::2])})"


def lean_source(name, values):
    return (
        "module\n\n"
        "public import BinaryDeletionFormalization.NatTable\n\n"
        "set_option maxRecDepth 65536\nset_option maxHeartbeats 0\n\n"
        "@[expose] public section\n\n"
        "namespace BinaryDeletion.BD01\n\n"
        "/-- Generated BD-01 data. Correctness is checked separately. -/\n"
        f"def {name} : NatTable :=\n{tree(values)}\n\n"
        "end BinaryDeletion.BD01\n"
    )


def root_todo(rows):
    pool = (1 << len(rows)) - 1
    for _ in range(10):
        color = pool
        while color:
            vertex = color.bit_length() - 1
            bit = 1 << vertex
            pool ^= bit
            color &= ~(bit | rows[vertex])
    return pool


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="Rewrite generated tables")
    args = parser.parse_args()
    tables = input_tables()
    for name, values in tables.items():
        path = MODULES / (name[0].upper() + name[1:] + ".lean")
        source = lean_source(name, values)
        if args.write:
            path.write_text(source, encoding="utf-8", newline="\n")
        elif source != path.read_text(encoding="utf-8"):
            raise SystemExit(f"{path.name} differs from regenerated data")
    expected = root_todo(tables["edgeTable"])
    root_file = MODULES / "BD01Data.lean"
    root_source = root_file.read_text(encoding="utf-8")
    root_pattern = r"(?m)^def rootTodo : Nat := ([0-9]+)$"
    recorded = re.search(root_pattern, root_source)
    if not recorded:
        raise SystemExit("Root colouring mask declaration is missing")
    if args.write:
        local = re.sub(root_pattern, f"def rootTodo : Nat := {expected}", root_source)
        root_file.write_text(local, encoding="utf-8", newline="\n")
    elif int(recorded.group(1)) != expected:
        raise SystemExit("Root colouring mask differs from regenerated data")
    print(f"Verified five input tables and root mask ({expected.bit_count()} root branches).")


if __name__ == "__main__":
    main()
