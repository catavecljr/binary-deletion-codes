import BinaryDeletionFormalization.FrozenTree

open BinaryDeletion.FrozenTree

-- Two disjoint copies of the path 0-2-3-1, with the same relative vertex order.
-- The third colour has vertices 3 and 7. Each requires its own child tag.
private def paths : Array Nat := #[4, 8, 9, 6, 64, 128, 144, 96]

example : replay #[0] 2 #[0] = some 1 := by decide +kernel
example : replay #[0] 1 #[1] = none := by decide +kernel
example : replay paths 3 #[1, 1, 1] = some 3 := by decide +kernel
example : replay paths 3 #[] = none := by decide +kernel
example : replay paths 3 #[1, 1] = none := by decide +kernel
example : replay paths 3 #[1, 1, 1, 0] = none := by decide +kernel
example : replay paths 3 #[2, 1, 1] = none := by decide +kernel
example : replay paths 3 #[1, 0, 1] = none := by decide +kernel

#check replay_sound
#print axioms BinaryDeletion.FrozenTree.replay_sound
#print axioms BinaryDeletion.FrozenTree.replay_consumes

#eval [("cardinality leaf", replay #[0] 2 #[0]),
  ("missing colour cutoff", replay #[0] 1 #[1]),
  ("complete children", replay paths 3 #[1, 1, 1]),
  ("truncated root", replay paths 3 #[]),
  ("missing child", replay paths 3 #[1, 1]),
  ("trailing byte", replay paths 3 #[1, 1, 1, 0]),
  ("illegal tag", replay paths 3 #[2, 1, 1]),
  ("false cardinality prune", replay paths 3 #[1, 0, 1])]

-- The release review adds explicit cases at the cardinality and colour cutoffs.
example : replay #[0] 2 #[1] = none := by decide +kernel
example : replay #[0, 0] 2 #[1] = some 1 := by decide +kernel
example : replay #[2, 1] 2 #[1] = none := by decide +kernel

#eval [("branch at cardinality leaf", replay #[0] 2 #[1]),
       ("immediate colour cutoff", replay #[0, 0] 2 #[1]),
       ("missing child on an edge", replay #[2, 1] 2 #[1])]
