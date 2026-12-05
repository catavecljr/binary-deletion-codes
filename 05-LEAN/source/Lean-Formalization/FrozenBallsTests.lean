module

import BinaryDeletionFormalization.FrozenBalls

open BinaryDeletion.Frozen

example : decodeBallRecords 2 ⟨#[1, 2, 255, 0, 0, 128]⟩ = some [513, 255, 32768] := by decide
example : decodeBallRecords 1 ⟨#[]⟩ = some [] := by decide
example : decodeBallRecords 0 ⟨#[]⟩ = none := by decide
example : decodeBallRecords 2 ⟨#[1, 2, 3]⟩ = none := by decide
example : decodeBallRecords 2 ⟨#[1]⟩ = none := by decide

#print axioms BinaryDeletion.Frozen.decodeFixed_flatten
#print axioms BinaryDeletion.Frozen.decodeFixed_misaligned
#print axioms BinaryDeletion.Frozen.mem_iff_of_checkBallRows
