import BinaryDeletionFormalization.FrozenGraph

open BinaryDeletion.FrozenGraph

-- Original sorted masks 1, 2, 3, 4 have degrees 2, 2, 1, 3.
example : permutation #[1, 2, 3, 4] = [3, 0, 1, 2] := by decide +kernel
example : orderedMasks #[1, 2, 3, 4] = #[4, 1, 2, 3] := by decide +kernel
example : rows #[4, 1, 2, 3] = #[14, 5, 3, 1] := by decide +kernel

#print axioms BinaryDeletion.FrozenGraph.has_row
#print axioms BinaryDeletion.FrozenGraph.permutation_mem
