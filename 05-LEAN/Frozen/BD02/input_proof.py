"""Bind the BD-02 inputs to the frozen archive and check their word/row correspondence.

Run on a hosted runner with the repository Lean toolchain selected. The coverage
stage also needs BinaryDeletionFormalization.FrozenCoverage on LEAN_PATH.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import os
from pathlib import Path
import shlex
import shutil
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BASE = "13f2aa36b5cafde4ed13be43c37e7df21061eb8e"
CERT = Path("03-VERIFIER/original/DC/certificate")
BALLS = "balls_12_4.bin"
TREE = "no_clique_tree_12_4.bin"
FILES = {
    BALLS: (80256, "faa0130a7fd1ffaac267eeaaf0da6557b4b05ea414980ef6580a282fe5c79d7a"),
    TREE: (75, "d67717c08947c9234faf18674a322d0ef4328bb90d6b2ef54933fd2cafb08d7c"),
}
NS = "BinaryDeletion.Frozen.BD02"
INPUTS = "FrozenBD02Inputs"
ROUTES = "FrozenBD02Routes"
WIDTH = 32
SIZE = 2508


def archive_files():
    data = {}
    for file, (size, digest) in FILES.items():
        rel = CERT / file
        cmd = ["git", "-C", str(ROOT), "cat-file", "blob", f"{BASE}:{rel.as_posix()}"]
        print("$", shlex.join(cmd), flush=True)
        result = subprocess.run(cmd, stdout=subprocess.PIPE)
        print(f"exit={result.returncode}", flush=True)
        result.check_returncode()
        frozen = result.stdout
        if len(frozen) != size or sha256(frozen).hexdigest() != digest:
            raise ValueError(f"bad archive size or SHA-256: {file}")
        if (ROOT / rel).read_bytes() != frozen:
            raise ValueError(f"checkout differs from frozen blob: {file}")
        print(f"{file} size={size} sha256={digest} checkout_equal=true", flush=True)
        data[file] = frozen
    return data


def lookup(name, values):
    chunks = []
    definitions = []
    for start in range(0, len(values), 64):
        chunk = f"{name}Chunk{start // 64}"
        chunks.append(chunk)
        literals = ", ".join(hex(n) for n in values[start:start + 64])
        definitions.append(f"private def {chunk} : Array Nat := #[{literals}]")
    definitions.append(f"private def {name}Chunks := #[{', '.join(chunks)}]")
    definitions.append(f"def {name} (i : Nat) : Nat :=\n"
                       f"  (({name}Chunks[i / 64]?).getD #[])[i % 64]?.getD 0")
    return "\n".join(definitions)


def emit(out, name, imports, body):
    imports = "\n".join(f"import {dep}" for dep in imports)
    (out / f"{name}.lean").write_text(
        f"{imports}\n\nnamespace {NS}\n\n{body}\n\nend {NS}\n",
        encoding="utf8", newline="\n")


def generate_inputs(out, rows, tree):
    emit(out, INPUTS, ["Init", "Init.Data.List.OfFn"], lookup("ballAt", rows) + """

def appendLE : Nat → Nat → ByteArray → ByteArray
  | 0, _, bytes => bytes
  | remaining + 1, value, bytes =>
    appendLE remaining (value / 256) (bytes.push value.toUInt8)

def boundRows := List.ofFn (fun i : Fin 2508 => ballAt i.val)
def ballBytes := boundRows.foldl (fun acc word => appendLE 32 word acc) ByteArray.empty

theorem boundRows_index (b : Nat) :
    b ∈ boundRows ↔ ∃ i < 2508, ballAt i = b := by
  unfold boundRows
  rw [List.mem_ofFn]
  constructor
  · intro ex
    obtain ⟨i, h⟩ := ex
    exact ⟨i.val, i.isLt, h⟩
  · intro ex
    obtain ⟨i, hi, h⟩ := ex
    exact ⟨⟨i, hi⟩, h⟩
""" + f"\ndef treeBytes : ByteArray := ⟨#[{', '.join(map(str, tree))}]⟩")


def mask(word):
    # Prepending one bit to the subsequence moves its index by 2^(k-1).
    outputs = [1] + [0] * 8
    for i in range(12):
        bit = (word >> i) & 1
        for k in range(8, 0, -1):
            outputs[k] |= outputs[k-1] << ((1 << (k-1)) * bit)
    return outputs[8]


def generate_coverage(out, rows):
    if len(rows) != SIZE or any(x >= y for x, y in zip(rows, rows[1:])):
        raise ValueError("bad row count or order")
    indices = {ball: i for i, ball in enumerate(rows)}
    route = [0] * 4096
    witness = [None] * SIZE
    for w in range(4096):
        ball = mask(w)
        if ball & (1 | (1 << 255)):
            continue
        i = indices[ball]
        route[w] = i
        if witness[i] is None:
            witness[i] = w
    if None in witness:
        raise ValueError("missing retained-word witness for a frozen row")
    emit(out, ROUTES, [INPUTS, "BinaryDeletionFormalization.FrozenCoverage"],
         "\n\n".join([lookup("route", route), lookup("witness", witness),
             "open BinaryDeletion.Frozen.Coverage\n"
             "def wordPredicate := wordOK 12 4 2508 ballAt route\n"
             "def rowPredicate := rowOK 12 4 ballAt witness\n"
             "def orderPredicate (i : Nat) := decide (ballAt i < ballAt (i + 1))"]))

    header = ("open BinaryDeletion.Frozen.Coverage\n"
              "set_option maxHeartbeats 0\nset_option maxRecDepth 64000\n\n")
    mods = []
    assembly = []
    for label, length in [("word", 4096), ("row", SIZE), ("order", SIZE-1)]:
        pred = label + "Predicate"
        leaves = []
        for block in range(0, length, 256):
            name = f"FrozenBD02{label.capitalize()}{block:04}"
            body = []
            for start in range(block, min(length, block + 256), 64):
                count = min(length - start, 64)
                theorem = f"{label}From{start}"
                body.append(f"theorem {theorem} : Span {pred} {start} {count} := by\n"
                            "  apply span_of_check\n  decide +kernel")
                leaves.append((start, count, theorem))
            emit(out, name, [ROUTES], header + "\n\n".join(body))
            mods.append(name)
        while len(leaves) > 1:
            joined = []
            for (s, a, left), (t, b, right) in zip(leaves[::2], leaves[1::2]):
                assert s + a == t
                thm = f"{label}Interval{s}_{a+b}"
                assembly.append(f"theorem {thm} : Span {pred} {s} {a+b} :=\n"
                                f"  span_append (start := {s}) (lenA := {a}) (lenB := {b}) {left} {right}")
                joined.append((s, a+b, thm))
            if len(leaves) % 2:
                joined.append(leaves[-1])
            leaves = joined
        name = "frozenOrderSteps" if label == "order" else label + "Span"
        assembly.append(f"theorem {name} : Span {pred} 0 {length} := {leaves[0][2]}")
    assembly.append("""theorem frozen_membership (b : Nat) :
    b ∈ boundRows ↔ (∃ w : Word 12, wordBallMask 12 4 w = b) ∧ retainedMask 12 4 b = true :=
  membership (n := 12) (t := 4) boundRows_index wordSpan rowSpan b

#check frozen_membership
#print axioms frozen_membership""")
    emit(out, "FrozenBD02Coverage", mods, header + "\n\n".join(assembly))
    return mods


def run(cmd, out, logs, label):
    env = os.environ.copy()
    env["LEAN_PATH"] = os.pathsep.join(filter(None, [str(out), env.get("LEAN_PATH")]))
    log = logs / (label + ".log")
    with log.open("wb") as f:
        f.write(("$ " + shlex.join(cmd) + "\n").encode())
        f.flush()
        result = subprocess.run(cmd, cwd=out, env=env, stdout=f, stderr=subprocess.STDOUT)
        f.write(f"\nexit={result.returncode}\n".encode())
    print(f"{shlex.join(cmd)} exit={result.returncode} log={log}", flush=True)
    if result.returncode:
        print(log.read_text(encoding="utf8", errors="replace"), flush=True)
        result.check_returncode()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("output", type=Path)
    p.add_argument("logs", type=Path)
    p.add_argument("--stage", choices=["all", "bind", "coverage"], default="all")
    args = p.parse_args()
    out, logs = args.output.resolve(), args.logs.resolve()
    if out == ROOT or ROOT in out.parents:
        p.error("write generated modules outside the checkout")
    out.mkdir(parents=True, exist_ok=True)
    logs.mkdir(parents=True, exist_ok=True)
    data = archive_files()
    rows = [int.from_bytes(data[BALLS][i:i+WIDTH], "little")
            for i in range(0, len(data[BALLS]), WIDTH)]

    def compile_module(name):
        run(["lean", "--threads=1", "-o", name + ".olean", name + ".lean"], out, logs, name)

    if args.stage in ("all", "bind"):
        generate_inputs(out, rows, data[TREE])
        compile_module(INPUTS)
        shutil.copyfile(HERE / "InputExport.lean", out / "InputExport.lean")
        with tempfile.TemporaryDirectory(dir=out) as folder:
            run(["lean", "--run", "InputExport.lean", folder], out, logs, "export")
            for name, blob in data.items():
                exported = (Path(folder) / name).read_bytes()
                if exported != blob:
                    raise ValueError(f"Lean export differs from frozen {name}")
                print(f"Lean output {name} size={len(exported)} sha256={sha256(exported).hexdigest()} "
                      "byte_equal=true", flush=True)
    if args.stage in ("all", "coverage"):
        modules = generate_coverage(out, rows)
        compile_module(ROUTES)
        with ThreadPoolExecutor(max_workers=2) as pool:
            for i in range(0, len(modules), 2):
                list(pool.map(compile_module, modules[i:i+2]))
        compile_module("FrozenBD02Coverage")
        for src, dest in [("InputOrder", "FrozenBD02Order"), ("InputDecode", "FrozenBD02Decode")]:
            shutil.copyfile(HERE / f"{src}.lean", out / f"{dest}.lean")
            compile_module(dest)
        shutil.copyfile(HERE / "InputReject.lean", out / "InputReject.lean")
        run(["lean", "--run", "InputReject.lean"], out, logs, "reject-ball")


if __name__ == "__main__":
    main()
