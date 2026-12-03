"""Generate owner-table proofs as 64 by 64 bit rectangles."""

from argparse import ArgumentParser
from pathlib import Path

from generate_residual import join_checks, module_header, write


parser = ArgumentParser(description=__doc__)
parser.add_argument("--repository", type=Path, required=True)
parser.add_argument("--case", type=int, choices=(3, 5), default=5)
args = parser.parse_args()
root = args.repository / "05-LEAN/source/Lean-Formalization/BinaryDeletionFormalization"
label = f"BD{args.case:02}"
ns = f"BinaryDeletion.{label}"
rows, cols = {3: (128, 8), 5: (512, 16)}[args.case]
import_data = f"public import BinaryDeletionFormalization.{label}Data"
import_owner = "public import BinaryDeletionFormalization.OwnerTranspose"

write(root / f"{label}Grid.lean", module_header(import_data + "\n" + import_owner, ns, True) + f"""open Residual

def tile (i : Nat) : Bool := blockOK model (i / {cols}) (i % {cols})

def ownerFits (i : Nat) : Bool := decide (model.owner i < 2 ^ {64 * rows})

end {ns}
""")

imports = [f"public import BinaryDeletionFormalization.{label}Grid"]
totals = []
for kind, predicate, count, batch, width in (
    ("Grid", "tile", rows * cols, 64, 8),
    ("Fits", "ownerFits", 64 * cols, 128, 32),
):
    groups = []
    for first in range(0, count, batch):
        tag = f"Owner{kind}{first:05}"
        imports.append(f"import BinaryDeletionFormalization.{label}Proofs.{tag}")
        pieces = [(r, r + width, f"slice{r:05}") for r in range(first, first + batch, width)]
        steps = "\n".join(f"private theorem {name} : BD01.scan {predicate} {width} {lo} = true := by decide +kernel"
                          for lo, _, name in pieces)
        groups.append((first, first + batch, f"check{tag}"))
        write(root / f"{label}Proofs" / f"{tag}.lean", module_header(imports[0], ns) + f"""{steps}

theorem check{tag} : BD01.scan {predicate} {batch} {first} = true :=
  {join_checks(predicate, pieces)}

end {ns}
""")
    totals.append(f"private theorem all{kind} : BD01.scan {predicate} {count} 0 = true :=\n"
                  f"  {join_checks(predicate, groups)}\n")

write(root / f"{label}OwnerValidity.lean", module_header("\n".join(imports), ns) + "\n".join(totals) + f"""
theorem checkedOwners (i : Nat) (hi : i < {64 * cols}) : owners i = true := by
  apply Residual.ownerOfBlocks (rows := {rows}) (cols := {cols}) (by decide +kernel) ?_ ?_ i hi
  · intro o ho
    exact of_decide_eq_true (BD01.scan_at allFits (Nat.zero_le o) (by simpa using ho))
  · intro r hr c hc
    have h := BD01.scan_at allGrid (Nat.zero_le ({cols} * r + c)) (by omega)
    have hd : ({cols} * r + c) / {cols} = r := by omega
    have hm : ({cols} * r + c) % {cols} = c := by omega
    simpa [tile, hd, hm] using h

end {ns}
""")

source = root / f"{label}Validity.lean"
content = source.read_text(encoding="utf-8")
parts = content.splitlines()
parts = [line for line in parts if f"{label}Proofs.Owners" not in line and f".{label}OwnerValidity" not in line and
         not line.startswith(("private theorem allOwners", "  (@BD01.combine owners"))]
parts.insert(parts.index(import_data) + 1, f"public import BinaryDeletionFormalization.{label}OwnerValidity")
content = "\n".join(parts).replace("owners i hi := BD01.scan_at allOwners (Nat.zero_le i) (by simpa using hi)",
                                    "owners i hi := checkedOwners i hi")
write(source, content + "\n")
