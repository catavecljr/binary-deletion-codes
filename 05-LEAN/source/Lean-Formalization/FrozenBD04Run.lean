import BinaryDeletionFormalization.FrozenBalls
import BinaryDeletionFormalization.FrozenGraph
import BinaryDeletionFormalization.FrozenTree
import FrozenBD04Inputs

open BinaryDeletion

/-- Runtime diagnostics on the exact bytes. Kernel proofs are checked separately. -/
def main : IO Unit := do
  let some masks := Frozen.decodeBallRecords 64 Frozen.BD04.ballBytes
    | throw (IO.userError "Invalid 64-byte candidate sequence")
  IO.println s!"decoded masks={masks.length} bytes={Frozen.BD04.ballBytes.size}"
  let expected := Frozen.candidateMasks 14 5
  unless masks.length == 9438 && masks == expected do
    throw (IO.userError "Decoded rows differ from complete canonical deletion balls")
  IO.println "complete candidate comparison=true"
  let data := Frozen.BD04.ballBytes.data
  let swapped := data.extract 64 128 ++ data.extract 0 64 ++ data.extract 128 data.size
  let duplicated := data ++ data.extract (data.size - 64) data.size
  for (label, changed) in [("partial ball", data.pop), ("swapped balls", swapped),
                           ("duplicate ball", duplicated)] do
    let decoded := Frozen.decodeBallRecords 64 ⟨changed⟩
    let accepts := decoded.any (· == expected)
    IO.println s!"{label}: accepted={accepts}"
    if accepts then throw (IO.userError s!"accepted malformed input: {label}")
  let ordered := FrozenGraph.orderedMasks masks.toArray
  let graph := FrozenGraph.rows ordered
  let count := FrozenTree.replay graph 5 Frozen.BD04.treeBytes.data
  IO.println s!"vertices={graph.size} target=5 input_bytes={Frozen.BD04.treeBytes.size} replay={repr count}"
  unless count == some 48 do throw (IO.userError "Expected exactly 48 consumed bytes")

  let tree := Frozen.BD04.treeBytes.data
  let bad := [("truncated", tree.pop), ("trailing", tree.push 1),
              ("illegal root tag", tree.set! 0 2), ("false root leaf", tree.set! 0 0),
              ("false child leaf", tree.set! 1 0), ("missing required child", tree.extract 0 1)]
  for (label, input) in bad do
    let result := FrozenTree.replay graph 5 input
    IO.println s!"{label}: {repr result}"
    unless result.isNone do throw (IO.userError s!"accepted malformed input: {label}")
