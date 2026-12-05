import BinaryDeletionFormalization.FrozenIncidence

open BinaryDeletion BinaryDeletion.FrozenIncidence

-- Four ranked masks; vertices 0 and 3 share output 0.
private def masks (i : Nat) : Nat := (#[1, 6, 2, 5] : Array Nat)[i]?.getD 0
private def owners (o : Nat) : Nat := (#[9, 6, 10] : Array Nat)[o]?.getD 0
private def packed : PackedBallTable 2 := .branch (.branch (.leaf 1) (.leaf 6)) (.branch (.leaf 2) (.leaf 5))

example : columnBlock (owners 0) 0 2 = packed.owners 0 := by decide +kernel
example : columnBlock 1 0 2 ≠ packed.owners 0 := by decide +kernel
example : checkRow masks id owners (fun _ => 6) 4 0 [0] = true := by decide +kernel
example : checkRow masks id owners (fun _ => 14) 4 0 [0] = false := by decide +kernel
example : checkRow masks id owners (fun _ => 6) 4 0 [] = false := by decide +kernel

#check BinaryDeletion.FrozenIncidence.row_sound
#print axioms BinaryDeletion.FrozenIncidence.row_sound
#print axioms BinaryDeletion.FrozenIncidence.column_block_sound
