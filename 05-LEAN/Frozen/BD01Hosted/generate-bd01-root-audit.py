"""Generate independent root checks before the child proofs finish."""
import json
from pathlib import Path
import re
import sys

work = Path(__file__).resolve().parent
case = work / "BD01"
metadata = json.loads((case / "inputs.json").read_bytes())
trace = json.loads((case / "root.json").read_bytes())
size, target, length = (metadata[name] for name in ("vertices", "target", "tree_bytes"))
initial = (1 << size) - 1
remaining, cursor = initial, 1
vertices = []
for child in trace["children"]:
    vertex = child["vertex"]
    if (child["start"] != cursor or child["end"] <= cursor or
            not 0 <= vertex < size or not (remaining >> vertex) & 1):
        raise ValueError(f"invalid root branch at offset {cursor}")
    vertices.append(vertex)
    remaining ^= 1 << vertex
    cursor = child["end"]
if cursor != length or remaining != int(trace["remaining"], 16):
    raise ValueError("root trace does not reach the frozen end")
todo = initial ^ remaining

source = f"""import FrozenWideBalancedCorrect
import BD01Ranked

open BinaryDeletion.FrozenWide
namespace BinaryDeletion.Frozen.BD01.Raw
set_option maxRecDepth 130000
set_option maxHeartbeats 0
set_option exponentiation.threshold 32768

def auditedRootOrder : List Nat := {vertices}
def auditedRootTodo : Nat := {hex(todo)}

theorem auditedRootLarge : small 15 {target} {hex(initial)} = false := by
  rw [← BinaryDeletion.FrozenWideBalanced.small_eq]
  decide +kernel

theorem auditedRootUncovered :
    uncovered row 15 {size} {target-1} {hex(initial)} = auditedRootTodo := by
  rw [← BinaryDeletion.FrozenWideBalanced.uncovered_eq]
  decide +kernel

theorem auditedRootSchedule :
    schedule row 15 {size} {size} auditedRootTodo [] = some auditedRootOrder := by
  rw [← BinaryDeletion.FrozenWideBalanced.schedule_eq]
  decide +kernel

theorem auditedRootStop : ({hex(remaining)} : Nat) &&& auditedRootTodo = 0 := by
  decide +kernel

theorem auditedRootFromWalk
    (walked : walk row (node row 15 {size} tagAt {target-1}) auditedRootOrder
      {hex(initial)} 1 = some ({hex(remaining)}, {length})) :
    node row 15 {size} tagAt {target} {hex(initial)} 0 = some {length} :=
  branch_of_walk (by decide +kernel) (by decide) auditedRootLarge
    auditedRootUncovered auditedRootSchedule walked auditedRootStop

#print axioms auditedRootLarge
#print axioms auditedRootUncovered
#print axioms auditedRootSchedule
#print axioms auditedRootStop
#print axioms auditedRootFromWalk
end BinaryDeletion.Frozen.BD01.Raw
"""
(work / "BD01RootAudit.lean").write_text(source, encoding="utf-8")

if sys.argv[1:] == ["--connect"]:
    if not (work / "BD01RootAudit.olean").is_file():
        raise FileNotFoundError("compile BD01RootAudit before connecting the root")
    root_module = work / "wide-bd01" / "BD01Subtree0.lean"
    root_text = root_module.read_text(encoding="utf-8")
    signature = (
        f"theorem frozenNode0 : node row 15 {size} tagAt {target} {hex(initial)}"
        f" 0 = some {length} :="
    )
    match = re.search(r"^def bd01At0Expected : List Nat := (\[.*\])$", root_text, re.M)
    if not match or json.loads(match.group(1)) != vertices or signature not in root_text:
        raise ValueError("the generated root theorem does not match the audited trace")
    replacement = f"{signature}\n  auditedRootFromWalk bd01At0Walk\n\n"
    start = root_text.index(signature)
    end = root_text.index("end BinaryDeletion.Frozen.BD01.Raw", start)
    if "import BD01RootAudit\n" not in root_text:
        backup = root_module.with_suffix(".before-root-audit")
        if not backup.is_file():
            backup.write_text(root_text, encoding="utf-8")
        root_module.write_text(
            "import BD01RootAudit\n" + root_text[:start] + replacement + root_text[end:],
            encoding="utf-8",
        )
