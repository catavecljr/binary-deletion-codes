import BinaryDeletionFormalization.FrozenTree
import FrozenBD02Inputs
import FrozenBD02GraphInputs

open BinaryDeletion.FrozenTree BinaryDeletion.Frozen.BD02

-- The only edge needs a child. It cannot terminate at an immediate colour cutoff.
example : replay #[2, 1] 2 #[1] = none := by decide +kernel
example : replay #[0] 2 #[0] = some 1 := by decide +kernel
example : replay #[0] 2 #[1] = none := by decide +kernel

/-- Run all mutations against the ranked rows used in the BD-02 kernel proof. -/
def main : IO Unit := do
  let tree := treeBytes.data
  let check := replayIndexed rowAtRank 2508 5
  let valid := check tree
  IO.println s!"vertices=2508 target=5 input_bytes={tree.size} replay={repr valid}"
  unless tree.size == 75 && valid == some 75 do
    throw (IO.userError "the unmodified frozen tree must consume exactly 75 bytes")
  let mutations := [("truncated", tree.pop), ("trailing", tree.push 1),
    ("illegal root tag", tree.set! 0 2), ("false root leaf", tree.set! 0 0),
    ("false child leaf", tree.set! 1 0), ("missing required subtree", tree.extract 0 1)]
  for (label, changed) in mutations do
    let result := check changed
    IO.println s!"{label}: {repr result}"
    unless result.isNone do
      throw (IO.userError s!"unexpected acceptance of {label}")
