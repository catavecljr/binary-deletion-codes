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
