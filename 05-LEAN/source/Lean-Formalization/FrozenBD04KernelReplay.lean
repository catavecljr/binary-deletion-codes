import BinaryDeletionFormalization.FrozenTree
import FrozenBD04Inputs
import FrozenBD04GraphInputs

open BinaryDeletion.FrozenTree

namespace BinaryDeletion.Frozen.BD04

-- The row/order certificate is a separate obligation. This theorem tests the
-- concrete kernel cost of reinterpreting the actual bytes on the supplied rows.
set_option maxRecDepth 200000 in
set_option maxHeartbeats 0 in
theorem consumesFrozenTreeOnSuppliedRows :
    replayIndexed rowAtRank 9438 5 treeBytes.data = some 48 := by decide +kernel

#check consumesFrozenTreeOnSuppliedRows
#print axioms consumesFrozenTreeOnSuppliedRows

end BinaryDeletion.Frozen.BD04
