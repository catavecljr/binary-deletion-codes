"""Bind the two BD-04 Lean constants to the archived v0.1.0 bytes.

Run in hosted CI with Python 3.12, Git and Lean 4.36.0 on PATH.
Supply an output directory outside the repository, e.g. "$RUNNER_TEMP/bd04".
A shallow checkout must fetch the pinned archive commit before invoking this script.
"""
import argparse
import hashlib
import os
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[2]
BASE = "13f2aa36b5cafde4ed13be43c37e7df21061eb8e"
CERTS = Path("03-VERIFIER/original/DC/certificate")
# File, Lean name, literal width, size, SHA-256 of the complete binary.
INPUTS = (
    ("balls_14_5.bin", "ballBytes", 64, 604032,
     "577c1667d81b7cee9f70fc01db926e17edf23119b4205904ece9b28df3ce3223"),
    ("no_clique_tree_14_5.bin", "treeBytes", 1, 48,
     "5bf90435cd45d0475cbb0ace7e7e3a672ed2a3a4984ad3e8624d8878725a9c2e"),
)
NAMESPACE = "BinaryDeletion.Frozen.BD04"
HEADER = """-- Generated from immutable Git blobs by bind_bd04.py.
import Init
import Init.Data.List.OfFn

namespace BinaryDeletion.Frozen.BD04

def appendLE : Nat → Nat → ByteArray → ByteArray
  | 0, _, bytes => bytes
  | remaining + 1, value, bytes =>
      appendLE remaining (value / 256) (bytes.push value.toUInt8)

private def unpack (width : Nat) (chunks : Array (Array Nat)) : ByteArray :=
  chunks.foldl (fun bytes words =>
    words.foldl (fun acc word => appendLE width word acc) bytes) ByteArray.empty
"""


def references():
    result = {}
    for filename, _, _, size, digest in INPUTS:
        relative = CERTS / filename
        source = f"{BASE}:{relative.as_posix()}"
        args = ["git", "-C", str(ROOT), "cat-file", "blob", source]
        print("$", subprocess.list2cmdline(args), flush=True)
        data = subprocess.check_output(args)
        if (ROOT / relative).read_bytes() != data:
            raise ValueError(f"working tree differs from {source}")
        if len(data) != size or hashlib.sha256(data).hexdigest() != digest:
            raise ValueError(f"wrong archive size or SHA-256 for {source}")
        print(f"exit=0 length={size} sha256={digest} worktree_equal=true", flush=True)
        result[filename] = data
    return result


def literal_chunks(name, width, data):
    # Pad each decoded number back to its full width, including leading zero bits.
    if len(data) % width:
        raise ValueError("incomplete fixed-width literal")
    names = []
    lines = []
    for start in range(0, len(data), 64 * width):
        section = data[start:start + 64 * width]
        words = [int.from_bytes(section[i:i + width], "little")
                 for i in range(0, len(section), width)]
        chunk = f"{name}Chunk{len(names)}"
        names.append(chunk)
        literals = ",\n  ".join(f"0x{word:x}" for word in words)
        lines.append(f"private def {chunk} : Array Nat := #[\n  {literals}]")
    chunks = ",\n  ".join(names)
    if name == "ballBytes":
        lines.append(f"def ballChunks : Array (Array Nat) := #[\n  {chunks}]")
        lines.append("""def ballAt (i : Nat) : Nat :=
  let chunk := ballChunks[i / 64]?.getD #[]
  chunk[i % 64]?.getD 0""")
        count = len(data) // width
        lines.append(f"def boundRows : List Nat := List.ofFn (fun i : Fin {count} => ballAt i.val)")
        lines.append(f"def ballBytes : ByteArray := boundRows.foldl (fun acc word => appendLE {width} word acc) ByteArray.empty")
        lines.append(f"""theorem boundRows_index (b : Nat) :
    b ∈ boundRows ↔ ∃ i < {count}, ballAt i = b := by
  unfold boundRows
  rw [List.mem_ofFn]
  constructor
  · intro ex
    obtain ⟨i, h⟩ := ex
    exact ⟨i.val, i.isLt, h⟩
  · intro ex
    obtain ⟨i, hi, h⟩ := ex
    exact ⟨⟨i, hi⟩, h⟩""")
    else:
        lines.append(f"def {name} : ByteArray := unpack {width} #[\n  {chunks}]")
    return "\n\n".join(lines)


def checked(args, cwd, env):
    print("$", subprocess.list2cmdline(args), flush=True)
    result = subprocess.run(args, cwd=cwd, env=env)
    print(f"exit={result.returncode}", flush=True)
    result.check_returncode()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--generate-only", action="store_true",
                        help="emit Lean input source and skip the hosted Lean byte roundtrip")
    args = parser.parse_args()
    out = args.output.resolve()
    if out == ROOT or ROOT in out.parents:
        parser.error("place generated inputs outside the Git checkout")
    out.mkdir(parents=True, exist_ok=True)
    data = references()
    blocks = [literal_chunks(name, width, data[filename])
              for filename, name, width, _, _ in INPUTS]
    module = out / "FrozenBD04Inputs.lean"
    module.write_text("\n\n".join([HEADER, *blocks, f"end {NAMESPACE}"]) + "\n",
                      encoding="utf-8", newline="\n")
    print(f"{module} sha256={hashlib.sha256(module.read_bytes()).hexdigest()}", flush=True)
    if args.generate_only:
        return

    env = os.environ.copy()
    env["ELAN_TOOLCHAIN"] = (ROOT / "05-LEAN/source/Lean-Formalization/lean-toolchain").read_text().strip()
    env["LEAN_PATH"] = str(out) + (os.pathsep + env["LEAN_PATH"] if env.get("LEAN_PATH") else "")
    checked(["lean", "-o", "FrozenBD04Inputs.olean", module.name], out, env)
    # A unique directory ensures that leftover outputs can never satisfy the comparison.
    with tempfile.TemporaryDirectory(dir=out) as roundtrip:
        exporter = out / "ExportBD04Inputs.lean"
        exporter.write_bytes(Path(__file__).with_name(exporter.name).read_bytes())
        checked(["lean", "--run", exporter.name, roundtrip], out, env)
        for filename, _, _, size, digest in INPUTS:
            result = (Path(roundtrip) / filename).read_bytes()
            if result != data[filename]:
                raise ValueError(f"Lean output differs from {BASE}:{filename}")
            print(f"Lean output {filename} length={size} sha256={digest} byte_equal=true", flush=True)


if __name__ == "__main__":
    main()
