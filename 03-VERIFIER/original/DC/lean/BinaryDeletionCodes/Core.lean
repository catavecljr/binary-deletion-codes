import Mathlib

set_option autoImplicit false

namespace BinaryDeletionCodes

/-- A binary word with exactly n coordinates. -/
abbrev Word (n : Nat) := Fin n → Bool

/-- An order-preserving choice of k positions from a word of length n. -/
def IncreasingPositions (k n : Nat) :=
  {f : Fin k → Fin n // StrictMono f}

/-- The output obtained by retaining k positions in their original order. -/
def IsSubsequence {k n : Nat} (u : Word k) (w : Word n) : Prop :=
  ∃ f : IncreasingPositions k n, ∀ i, u i = w (f.1 i)

/-- The exact-t deletion ball, represented as a set of length-k outputs. -/
def DeletionBall (n k : Nat) (w : Word n) : Set (Word k) :=
  {u | IsSubsequence u w}

/-- A code is t-deletion-correcting when distinct words have disjoint
    length-(n-t) deletion balls. -/
def IsDeletionCode (n k : Nat) (C : Finset (Word n)) : Prop :=
  ∀ ⦃x : Word n⦄, x ∈ C →
    ∀ ⦃y : Word n⦄, y ∈ C → x ≠ y →
      Disjoint (DeletionBall n k x) (DeletionBall n k y)

/-- The constant binary word. -/
def constantWord (n : Nat) (a : Bool) : Word n := fun _ => a

/-- Every length-k constant word is an output of the corresponding
    length-n constant word whenever an increasing position map is given. -/
theorem constantWord_is_subsequence {k n : Nat}
    (e : IncreasingPositions k n) (a : Bool) :
    IsSubsequence (constantWord k a) (constantWord n a) := by
  refine ⟨e, ?_⟩
  intro i
  rfl

/-- A deletion-correcting code cannot contain two distinct words that both
    admit the same constant length-k output. -/
theorem common_constant_output_impossible
    {n k : Nat} {C : Finset (Word n)}
    (hC : IsDeletionCode n k C) {x y : Word n}
    (hx : x ∈ C) (hy : y ∈ C) (hxy : x ≠ y)
    (a : Bool)
    (ex : IncreasingPositions k n) (ey : IncreasingPositions k n)
    (hex : ∀ i, x (ex.1 i) = a)
    (hey : ∀ i, y (ey.1 i) = a) : False := by
  have hdisj := hC hx hy hxy
  have hxmem : constantWord k a ∈ DeletionBall n k x := by
    refine ⟨ex, ?_⟩
    intro i
    exact (hex i).symm
  have hymem : constantWord k a ∈ DeletionBall n k y := by
    refine ⟨ey, ?_⟩
    intro i
    exact (hey i).symm
  exact (Set.disjoint_left.mp hdisj) hxmem hymem

/-- The arithmetic inequality used in the simultaneous normalization:
    n > 2t implies 2(n-t) > n. -/
theorem twice_remaining_gt
    (n t : Nat) (h : n > 2 * t) : 2 * (n - t) > n := by
  omega

end BinaryDeletionCodes
