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
  unless masks.length == 9438 && Frozen.checkBallRows 14 5 masks do
    throw (IO.userError "Decoded rows differ from complete canonical deletion balls")
  IO.println "complete candidate comparison=true"
  let ordered := FrozenGraph.orderedMasks masks.toArray
  let graph := FrozenGraph.rows ordered
  let count := FrozenTree.replay graph 5 Frozen.BD04.treeBytes.data
  IO.println s!"vertices={graph.size} target=5 input_bytes={Frozen.BD04.treeBytes.size} replay={repr count}"
  unless count == some 48 do throw (IO.userError "Expected exactly 48 consumed bytes")

  let tree := Frozen.BD04.treeBytes.data
  let bad := [("truncated", tree.pop), ("trailing", tree.push 1),
              ("illegal root tag", tree.set! 0 2), ("missing required child", tree.set! 1 0)]
  for (label, input) in bad do
    let result := FrozenTree.replay graph 5 input
    IO.println s!"{label}: {repr result}"
    unless result.isNone do throw (IO.userError s!"accepted malformed input: {label}")
