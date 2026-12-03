import Mathlib

namespace BinaryDeletion

/-- A binary word of length n, indexed from left to right by Fin n. -/
abbrev Word (n : Nat) := Fin n → Bool

/-- Encode the n-bit binary expansion of a natural number as a word.
    The leftmost bit is the most significant bit. -/
def wordFromNat (n x : Nat) : Word n :=
  fun i => Nat.testBit x (n - 1 - i.val)

/-- All subsequences of a fixed length, represented as a finite set.
    The recursion either deletes the first symbol or keeps it. -/
def subsequencesOfLength {α : Type} [DecidableEq α] :
    List α → Nat → Finset (List α)
  | _, 0 => {[]}
  | [], _ + 1 => ∅
  | a :: xs, k + 1 =>
      subsequencesOfLength xs (k + 1) ∪
        (subsequencesOfLength xs k).image (fun ys => a :: ys)

/-- The exact-t-deletion ball: all subsequences of length n-t. -/
def deletionBall (n t : Nat) (w : Word n) : Finset (List Bool) :=
  subsequencesOfLength (List.ofFn w) (n - t)

/-- A code is t-deletion-correcting iff its exact-t deletion balls
    are pairwise disjoint. -/
def IsDeletionCode (n t : Nat) (C : Finset (Word n)) : Prop :=
  ∀ ⦃u⦄, u ∈ C →
    ∀ ⦃v⦄, v ∈ C →
      u ≠ v →
        Disjoint (deletionBall n t u) (deletionBall n t v)

/-- The two constant outputs of length n-t. -/
def zeroOutput (n t : Nat) : List Bool := List.replicate (n - t) false
def oneOutput (n t : Nat) : List Bool := List.replicate (n - t) true

/-- Distinct deletion balls that avoid both constant outputs.
    These are the vertices in the reduced compatibility graph. -/
def admissibleBalls (n t : Nat) : Finset (Finset (List Bool)) :=
  ((Finset.univ : Finset (Word n)).image (deletionBall n t)).filter
    (fun B => zeroOutput n t ∉ B ∧ oneOutput n t ∉ B)

/-- A clique in the compatibility graph: distinct vertices have disjoint balls. -/
def IsBallClique (n t : Nat)
    (S : Finset (Finset (List Bool))) : Prop :=
  S ⊆ admissibleBalls n t ∧
    ∀ ⦃A⦄, A ∈ S →
      ∀ ⦃B⦄, B ∈ S →
        A ≠ B → Disjoint A B

/-- There is no clique of the indicated cardinality or larger. -/
def NoBallClique (n t k : Nat) : Prop :=
  ∀ S, IsBallClique n t S → S.card < k

/-- Exact finite optimum: a construction of size m and a proof
    that no deletion-correcting code is larger. -/
def IsExactOptimum (n t m : Nat) : Prop :=
  (∃ C : Finset (Word n), IsDeletionCode n t C ∧ C.card = m) ∧
    (∀ C : Finset (Word n), IsDeletionCode n t C → C.card ≤ m)

end BinaryDeletion
