"""Generate untrusted graph rows for the BD-04 byte replay on a hosted runner."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path

from bind_bd04 import CERTS, ROOT, references

SIZE = 9438
CHUNK = 32
NS = "BinaryDeletion.Frozen.BD04"


def accessor(name, values):
    """Keep each kernel numeral array small and make indexing independent of other rows."""
    names = []
    for first in range(0, len(values), CHUNK):
        ident = f"{name}Part{first // CHUNK}"
        names.append(ident)
        nums = ",\n  ".join(hex(v) for v in values[first:first + CHUNK])
        yield f"private def {ident} : Array Nat := #[\n  {nums}]"
    chunks = ",\n  ".join(names)
    yield f"private def {name}Parts : Array (Array Nat) := #[\n  {chunks}]"
    yield f"""def {name} (i : Nat) : Nat :=
  let chunk := {name}Parts[i / {CHUNK}]?.getD #[]
  chunk[i % {CHUNK}]?.getD 0"""


def graph_inputs(folder):
    blob = references()["balls_14_5.bin"]
    masks = [int.from_bytes(blob[i:i+64], "little") for i in range(0, len(blob), 64)]
    spec = importlib.util.spec_from_file_location("frozen_audit", ROOT / "03-VERIFIER/independent/audit.py")
    audit = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(audit)
    original = audit.graph(masks, 9)
    meta = json.loads((ROOT / CERTS / "proof_tree_14_5.json").read_text(encoding="utf8"))
    width = (SIZE + 7) // 8
    h = hashlib.sha256()
    for row in original:
        h.update(row.to_bytes(width, "little"))
    if len(original) != SIZE or h.hexdigest() != meta["graph"]["adjacency_sha256"]:
        raise ValueError("original-order graph does not match the archived adjacency digest")
    degrees = [row.bit_count() for row in original]
    order = sorted(range(SIZE), key=lambda i: (-degrees[i], i))
    inverse = [0] * SIZE
    for rank, index in enumerate(order):
        inverse[index] = rank
    ordered = audit.graph([masks[i] for i in order], 9)
    # The tree trace generator consumes precisely these same rank-indexed literals.
    with (folder / "FrozenBD04OrderedRows.bin").open("wb") as out:
        for row in ordered:
            out.write(row.to_bytes(width, "little"))
    path = folder / "FrozenBD04GraphInputs.lean"
    with path.open("w", encoding="utf8", newline="\n") as out:
        out.write(f"-- Generated graph certificate payload.\nimport Init\n\nnamespace {NS}\n\n")
        for name, vals in [("rankToIndex",order),("indexToRank",inverse),("degreeAtRank",[degrees[i] for i in order]),("rowAtRank",ordered)]:
            for declaration in accessor(name,vals):
                out.write(declaration + "\n\n")
        out.write(f"def graphRows : Array Nat := Array.ofFn (fun i : Fin {SIZE} => rowAtRank i.val)\n\nend {NS}\n")
    print(f"original_adjacency_sha256={h.hexdigest()} vertices={SIZE} edges={sum(degrees)//2}",flush=True)
    print(f"{path.name} size={path.stat().st_size} sha256={hashlib.sha256(path.read_bytes()).hexdigest()}",flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--inputs-only", action="store_true")
    parser.add_argument("--skip-inputs", action="store_true", help="reuse the already generated graph module")
    parser.add_argument("--first-row",type=int,default=0)
    parser.add_argument("--rows",type=int,default=1)
    parser.add_argument("--columns",type=int,default=64,help="9438 checks full rows; smaller ranges only calibrate")
    args=parser.parse_args()
    folder=args.output.resolve()
    if folder==ROOT or ROOT in folder.parents:
        parser.error("keep generated graph literals outside the checkout")
    if not (0 <= args.first_row < SIZE and 1 <= args.rows <= SIZE-args.first_row and 1 <= args.columns <= SIZE):
        parser.error("graph window outside the candidate range")
    if args.inputs_only and args.skip_inputs:
        parser.error("conflicting input modes")
    folder.mkdir(parents=True,exist_ok=True)
    if not args.skip_inputs:
        graph_inputs(folder)
    if not args.inputs_only:
        emit_window(folder,args.first_row,args.rows,args.columns)


def emit_window(folder,first,rows,columns):
    lines=["import FrozenBD04Inputs","import FrozenBD04GraphInputs",
           "import BinaryDeletionFormalization.FrozenGraphCertificate","",
           f"namespace {NS}","open BinaryDeletion.FrozenGraphCertificate","",
           "set_option maxHeartbeats 0","set_option maxRecDepth 80000",""]
    for rank in range(first,first+rows):
        lines += [f"theorem cells_{rank}_{columns} : checkCells ballAt rankToIndex rowAtRank {rank} 0 {columns} = true := by decide +kernel"]
        if columns==SIZE:
            lines += [f"theorem degree_{rank} : checkDegree rowAtRank degreeAtRank {SIZE} {rank} = true := by decide +kernel"]
        lines += [f"theorem order_{rank} : checkRank rankToIndex indexToRank degreeAtRank {SIZE} {rank} = true := by decide +kernel",
                  f"#print axioms cells_{rank}_{columns}",""]
    lines.append(f"end {NS}")
    path=folder/f"FrozenBD04GraphWindow_{first}_{rows}_{columns}.lean"
    path.write_text("\n".join(lines)+"\n",encoding="utf8",newline="\n")
    print(f"{path.name}: rank=[{first},{first+rows}) columns=[0,{columns})")

if __name__=="__main__":
    main()
