import FrozenFast

open BinaryDeletion.FrozenFast

namespace FrozenPackageFixtures

-- Both shipped trees contain only tag 1. A singleton graph admits a genuine
-- tag-0 cardinality leaf when the requested clique has size two.
theorem legalCardinalityLeaf :
    replayFile (fun _ => 0) 2 1 #[0] 2 = some 1 := by decide +kernel

#check legalCardinalityLeaf
#print axioms legalCardinalityLeaf

def check (row : Nat → Nat) (vertices bytes : Nat) (literal : ByteArray)
    (filename : System.FilePath) : IO Unit := do
  let tree := (← IO.FS.readBinFile filename).data
  unless tree.size == bytes && tree == literal.data do
    throw (IO.userError "runtime input differs from the frozen Lean tree")
  let parse := fun stream => replayFile row 15 vertices stream 6
  let valid := parse tree
  IO.println s!"vertices={vertices} target=6 input_bytes={tree.size} replay={repr valid}"
  unless valid == some bytes do
    throw (IO.userError "unmodified frozen input did not replay exactly")
  let mutations := [("truncated", tree.pop), ("trailing", tree.push 1),
    ("illegal root tag", tree.set! 0 2), ("false root leaf", tree.set! 0 0),
    ("false child leaf", tree.set! 1 0), ("missing required root child", tree.extract 0 1)]
  for (label, changed) in mutations do
    let result := parse changed
    IO.println s!"{label}: {repr result}"
    unless result.isNone do
      throw (IO.userError s!"unexpected acceptance of {label}")
  let leaf := replayFile (fun _ => 0) 2 1 #[0] 2
  IO.println s!"legal tag 0: {repr leaf}"
  unless leaf == some 1 do
    throw (IO.userError "legal tag 0 failed")

end FrozenPackageFixtures
