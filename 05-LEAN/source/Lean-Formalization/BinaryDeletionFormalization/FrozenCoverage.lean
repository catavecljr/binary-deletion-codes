module

public import BinaryDeletionFormalization.FrozenBalls

@[expose] public section

namespace BinaryDeletion.Frozen.Coverage

/-- A route index is only consulted for a word with neither constant output. -/
def wordOK (n t size : Nat) (row route : Nat → Nat) (w : Nat) : Bool :=
  let b := Residual.wordMask n t w
  if retainedMask n t b then decide (route w < size ∧ row (route w) = b) else true

/-- A reverse witness ties every stored row to an admissible word. -/
def rowOK (n t : Nat) (row witness : Nat → Nat) (i : Nat) : Bool :=
  decide (witness i < 2 ^ n ∧ retainedMask n t (row i) = true ∧
    Residual.wordMask n t (witness i) = row i)

def intervalCheck (p : Nat → Bool) (start count : Nat) : Bool :=
  (List.range count).all (fun offset => p (start + offset))

def Span (p : Nat → Bool) (start count : Nat) : Prop :=
  ∀ i, start ≤ i → i < start + count → p i = true

theorem span_of_check {p : Nat → Bool} {start count : Nat}
    (h : intervalCheck p start count = true) : Span p start count := by
  intro i hlo hhi
  have hoff : i - start < count := by omega
  have he : start + (i - start) = i := by omega
  have hp := List.all_eq_true.mp h (i - start) (List.mem_range.mpr hoff)
  simpa [he] using hp

theorem span_append {p : Nat → Bool} {start lenA lenB : Nat}
    (a : Span p start lenA) (b : Span p (start + lenA) lenB) :
    Span p start (lenA + lenB) := by
  intro i lo hi
  by_cases h : i < start + lenA
  · exact a i lo h
  · exact b i (by omega) (by omega)

/-- Shards in either direction may be checked independently and assembled
    with `span_append`. The row index must describe exactly the decoded table. -/
theorem membership {n t size : Nat} {rows : List Nat} {row route witness : Nat → Nat}
    (index : ∀ b, b ∈ rows ↔ ∃ i < size, row i = b)
    (forward : Span (wordOK n t size row route) 0 (2 ^ n))
    (backward : Span (rowOK n t row witness) 0 size) (b : Nat) :
    b ∈ rows ↔ (∃ w : Word n, wordBallMask n t w = b) ∧ retainedMask n t b = true := by
  constructor
  · intro hb
    obtain ⟨i, hi, rfl⟩ := (index b).mp hb
    have hp := backward i (Nat.zero_le _) (by simpa using hi)
    obtain ⟨_, retained, he⟩ := of_decide_eq_true hp
    exact ⟨⟨wordFromNat n (witness i), (Residual.wordMask_correct _ _ _).symm.trans he⟩, retained⟩
  · rintro ⟨⟨w, rfl⟩, retained⟩
    let i := binIndex (List.ofFn w)
    have hi : i < 2 ^ n := by simpa [i] using binIndex_lt (List.ofFn w)
    have eqMask : Residual.wordMask n t i = wordBallMask n t w := by
      simp [Residual.wordMask_correct, i, wordFromNat_binIndex]
    have hp := forward i (Nat.zero_le _) (by simpa using hi)
    have ok : route i < size ∧ row (route i) = wordBallMask n t w := by
      simpa [wordOK, eqMask, retained] using hp
    exact (index _).mpr ⟨route i, ok.1, ok.2⟩

end BinaryDeletion.Frozen.Coverage
