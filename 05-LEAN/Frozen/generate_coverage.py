"""Emit untrusted BD-04 lookup witnesses and their kernel-verifiable interval proofs."""

import argparse
from hashlib import sha256
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
BALLS = ROOT / "03-VERIFIER/original/DC/certificate/balls_14_5.bin"
DIGEST = "577c1667d81b7cee9f70fc01db926e17edf23119b4205904ece9b28df3ce3223"
NS = "BinaryDeletion.Frozen.BD04"
DATA = "FrozenBD04Routes"


def word_mask(word):
    # Prepend bits from right to left. Bit i denotes the big-endian output i.
    old = [1] + [0] * 9
    for offset in range(14):
        bit = (word >> offset) & 1
        for k in range(9, 0, -1):
            old[k] |= old[k - 1] << ((1 << (k - 1)) if bit else 0)
    return old[9]


def witnesses():
    data = BALLS.read_bytes()
    if len(data) != 9438 * 64 or sha256(data).hexdigest() != DIGEST:
        raise ValueError("wrong frozen BD-04 ball file")
    rows = [int.from_bytes(data[i:i+64], "little") for i in range(0, len(data), 64)]
    if any(a >= b for a, b in zip(rows, rows[1:])):
        raise ValueError("frozen rows must be strictly increasing")
    indices = {b: i for i, b in enumerate(rows)}
    route = [0] * 16384
    witness = [None] * len(rows)
    for word in range(len(route)):
        mask = word_mask(word)
        if mask & (1 | (1 << 511)):
            continue
        index = indices[mask]
        route[word] = index
        if witness[index] is None:
            witness[index] = word
    if None in witness:
        raise ValueError("a frozen row has no word witness")
    return route, witness


def lookup(name, values):
    parts = []
    names = []
    for i in range(0, len(values), 64):
        chunk = f"{name}Chunk{i//64}"
        names.append(chunk)
        vals = ", ".join(map(str, values[i:i+64]))
        parts.append(f"private def {chunk} : Array Nat := #[{vals}]")
    parts.append(f"private def {name}Chunks := #[{', '.join(names)}]")
    parts.append(f"def {name} (i : Nat) : Nat := (({name}Chunks[i / 64]?).getD #[])[i % 64]?.getD 0")
    return "\n".join(parts)


def emit(out, name, imports, body):
    header = "\n".join(f"import {mod}" for mod in imports)
    data = (f"{header}\n\nnamespace {NS}\nopen BinaryDeletion.Frozen.Coverage\n"
            "set_option maxHeartbeats 0\nset_option maxRecDepth 64000\n\n"
            f"{body}\n\nend {NS}\n")
    (out / (name + ".lean")).write_text(data, encoding="utf-8", newline="\n")


def group(out, label, start, count):
    name = f"FrozenBD04{label.capitalize()}{start:05}"
    thm = f"{label}{start:05}"
    emit(out, name, [DATA],
         f"theorem {thm} : Span {label}Predicate {start} {count} := by\n"
         "  apply span_of_check\n  decide +kernel")
    return name, (start, count, thm)


def combine(label, leaves):
    level = leaves
    body = []
    while len(level) > 1:
        following = []
        for i in range(0, len(level) - 1, 2):
            s, a, left = level[i]
            t, b, right = level[i+1]
            assert s + a == t
            nm = f"{label}Interval{s}_{a+b}"
            body.append(f"theorem {nm} : Span {label}Predicate {s} {a+b} :=\n"
                        f"  span_append (start := {s}) (lenA := {a}) (lenB := {b}) {left} {right}")
            following.append((s, a+b, nm))
        if len(level) % 2:
            following.append(level[-1])
        level = following
    return body, level[0][2]


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("output", type=Path)
    p.add_argument("--calibration", action="store_true",
                   help="only word interval [112,128) and row interval [0,16)")
    args = p.parse_args()
    out = args.output.resolve()
    if out == ROOT or ROOT in out.parents:
        p.error("put generated proof modules outside the checkout")
    out.mkdir(parents=True, exist_ok=True)
    route, witness = witnesses()
    emit(out, DATA, ["FrozenBD04Inputs", "BinaryDeletionFormalization.FrozenCoverage"],
         "\n\n".join([lookup("route", route), lookup("witness", witness),
                      "def wordPredicate := wordOK 14 5 9438 ballAt route",
                      "def rowPredicate := rowOK 14 5 ballAt witness"]))
    modules, body, final = [], [], {}
    for label, length, pilot in [("word", len(route), 112), ("row", len(witness), 0)]:
        specs = [(pilot, 16)] if args.calibration else [
            (i, min(64, length - i)) for i in range(0, length, 64)]
        leaves = []
        for start, size in specs:
            module, leaf = group(out, label, start, size)
            modules.append(module)
            leaves.append(leaf)
        if not args.calibration:
            joins, final[label] = combine(label, leaves)
            body.extend(joins)
    if not args.calibration:
        body.append(f"""theorem frozen_membership (b : Nat) :
    b ∈ boundRows ↔ (∃ w : Word 14, wordBallMask 14 5 w = b) ∧ retainedMask 14 5 b = true :=
  membership (n := 14) (t := 5) boundRows_index {final['word']} {final['row']} b""")
        emit(out, "FrozenBD04Coverage", modules, "\n\n".join(body))
    print(f"verified frozen digest {DIGEST}; strictly increasing rows={len(witness)}; words={len(route)}")
    print(f"generated {len(modules)} kernel proof modules in {out}")


if __name__ == "__main__":
    main()
