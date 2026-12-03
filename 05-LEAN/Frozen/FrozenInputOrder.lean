import FrozenBD04OrderWindows

namespace BinaryDeletion.Frozen.BD04

private theorem increasing_of_steps {a : Nat → Nat} {n : Nat}
    (step : ∀ i, i + 1 < n → a i < a (i + 1)) :
    ∀ i j, j < n → i < j → a i < a j := by
  intro i j
  induction j with
  | zero => omega
  | succ j ih =>
    intro hlarge hij
    by_cases eq : i = j
    · subst i
      exact step j hlarge
    · exact lt_trans (ih (by omega) (by omega)) (step j hlarge)

/-- The indices of the actual frozen ball file strictly order distinct masks.
The byte decoder preserves this index order, which also breaks degree ties in the graph. -/
theorem frozenIndexOrder : StrictMono (fun i : Fin 9438 => ballAt i.val) := by
  have step (i : Nat) (hi : i + 1 < 9438) : ballAt i < ballAt (i + 1) :=
    of_decide_eq_true (frozenOrderSteps i (Nat.zero_le i) (by omega))
  intro i j hij
  exact increasing_of_steps step i.val j.val j.isLt hij

#check frozenIndexOrder
#print axioms frozenIndexOrder

end BinaryDeletion.Frozen.BD04
