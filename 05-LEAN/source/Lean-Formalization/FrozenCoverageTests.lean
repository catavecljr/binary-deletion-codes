module

import BinaryDeletionFormalization.FrozenCoverage

open BinaryDeletion.Frozen.Coverage

/-- With no deletions, the six nonconstant three-bit words have distinct singleton balls. -/
private def row (i : Nat) : Nat := 1 <<< (i + 1)

example : Span (wordOK 3 0 6 row (· - 1)) 0 8 := by
  apply span_of_check
  decide +kernel

example : Span (rowOK 3 0 row (· + 1)) 0 6 := by
  apply span_of_check
  decide +kernel

example : intervalCheck (wordOK 3 0 6 row (fun _ => 0)) 0 8 = false := by decide +kernel
example : intervalCheck (rowOK 3 0 row (fun _ => 7)) 0 6 = false := by decide +kernel

#print axioms BinaryDeletion.Frozen.Coverage.membership
