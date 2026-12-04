module

public import BinaryDeletionFormalization.FrozenGraph

@[expose] public section

namespace BinaryDeletion.FrozenGraphCertificate

/-- Logical edge at two ranks, expressed on original candidate masks. -/
def edge (mask order : Nat → Nat) (i j : Nat) : Bool :=
  i != j && ((mask (order i) &&& mask (order j)) == 0)

/-- A certificate window checks supplied row bits against mask disjointness. -/
def checkCells (mask order row : Nat → Nat) (i first count : Nat) : Bool :=
  (List.range count).all fun k =>
    (row i).testBit (first + k) == edge mask order i (first + k)

theorem cell_at {mask order row : Nat → Nat} {i first count k : Nat}
    (h : checkCells mask order row i first count = true) (hk : k < count) :
    (row i).testBit (first + k) = edge mask order i (first + k) := by
  have hall := List.all_eq_true.mp h
  simpa using hall k (List.mem_range.mpr hk)

/-- Full-width windows can be split at arbitrary column boundaries. -/
theorem row_sound {mask order row : Nat → Nat} {i n : Nat}
    (cover : ∀ j < n, ∃ first count k,
      j = first + k ∧ k < count ∧ checkCells mask order row i first count = true)
    (j : Nat) (hj : j < n) :
    (row i).testBit j = edge mask order i j := by
  obtain ⟨a, c, k, rfl, hk, h⟩ := cover j hj
  exact cell_at h hk

/-- Cache the degree once per row. Subsequent ordering checks only use supplied degrees. -/
def checkDegree (row degree : Nat → Nat) (n i : Nat) : Bool :=
  decide (degree i = (List.range n).countP (fun j => (row i).testBit j))

theorem degree_sound {mask order row degree : Nat → Nat} {n i : Nat}
    (hdegree : checkDegree row degree n i = true)
    (hrow : ∀ j < n, (row i).testBit j = edge mask order i j) :
    degree i = (List.range n).countP (edge mask order i) := by
  have h : degree i = (List.range n).countP (fun j => (row i).testBit j) :=
    of_decide_eq_true hdegree
  rw [h]
  apply List.countP_congr
  intro j hj
  rw [hrow j (List.mem_range.mp hj)]

/-- Descending degree with the original vertex index breaking ties. -/
abbrev Earlier (order degree : Nat → Nat) (i j : Nat) : Prop :=
  degree i > degree j ∨ (degree i = degree j ∧ order i < order j)

/-- At i, check both inverse laws on the candidate interval and the adjacent ordering. -/
def checkRank (order inverse degree : Nat → Nat) (n i : Nat) : Bool :=
  decide (order i < n ∧ inverse i < n ∧ inverse (order i) = i ∧
    order (inverse i) = i ∧ (i + 1 < n → Earlier order degree i (i + 1)))

theorem rank_sound {order inverse degree : Nat → Nat} {n i : Nat}
    (h : checkRank order inverse degree n i = true) :
    order i < n ∧ inverse i < n ∧ inverse (order i) = i ∧
    order (inverse i) = i ∧ (i + 1 < n → Earlier order degree i (i + 1)) :=
  of_decide_eq_true h

theorem order_injective {order inverse degree : Nat → Nat} {n : Nat}
    (h : ∀ i < n, checkRank order inverse degree n i = true)
    {i j : Nat} (hi : i < n) (hj : j < n) (he : order i = order j) : i = j := by
  have h1 := (rank_sound (h i hi)).2.2.1
  have h2 := (rank_sound (h j hj)).2.2.1
  rw [he, h2] at h1
  exact h1.symm

theorem order_surjective {order inverse degree : Nat → Nat} {n : Nat}
    (h : ∀ i < n, checkRank order inverse degree n i = true)
    {j : Nat} (hj : j < n) : ∃ i < n, order i = j := by
  have spec := rank_sound (h j hj)
  exact ⟨inverse j, spec.2.1, spec.2.2.2.1⟩

end BinaryDeletion.FrozenGraphCertificate
