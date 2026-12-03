
import BinaryDeletionFormalization.BD01Data
import BinaryDeletionFormalization.M3_12

namespace BinaryDeletion.BD01

open CliqueSearch

/-- Logical assembly of the exact optimum. The three finite certificate
obligations remain explicit until their closed kernel proofs are supplied. -/
theorem exactOptimum_of_certificate
    (hm : Valid model)
    (hc : scan topCheck model.size 0 = true)
    (ht : rootTodo = uncovered model.row model.size 10 (allVertices model)) :
    IsExactOptimum 12 3 12 := by
  refine ⟨lower_12_3, ?_⟩
  intro C hC
  exact Nat.le_of_lt_succ (code_card_le_of_noBallClique hC (upper_from_top hm hc ht))

end BinaryDeletion.BD01
