module
public import Mathlib.Data.Finset.Card
public import Mathlib.Data.Fintype.Pi
public import Mathlib.Data.List.OfFn

@[expose] public section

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

/-- Finite-list form of deletion-correcting: every pair of distinct
    list entries has disjoint exact-t deletion balls. -/
def IsDeletionCodeList (n t : Nat) (L : List (Word n)) : Prop :=
  L.Pairwise (fun u v => Disjoint (deletionBall n t u) (deletionBall n t v))

/-- Pairwise on a list gives the relation for every two distinct members
    whenever the relation is symmetric. -/
theorem listPairwise_forall_mem_of_symmetric
    {α : Type} {r : α → α → Prop}
    (hsymm : ∀ a b, r a b → r b a) :
    ∀ {l : List α}, l.Pairwise r →
      ∀ {a b}, a ∈ l → b ∈ l → a ≠ b → r a b := by
  intro l
  induction l with
  | nil =>
      intro hp a b ha hb hab
      simp at ha
  | cons x xs ih =>
      intro hp a b ha hb hab
      rcases List.pairwise_cons.mp hp with ⟨hhead, htail⟩
      rcases List.mem_cons.mp ha with ha | ha
      · subst a
        rcases List.mem_cons.mp hb with hb | hb
        · subst b
          exact False.elim (hab rfl)
        · exact hhead b hb
      · rcases List.mem_cons.mp hb with hb | hb
        · subst b
          exact hsymm x a (hhead a ha)
        · exact ih htail ha hb hab

/-- A list certificate of pairwise-disjoint deletion balls yields the
    original finite-set definition after conversion to a finset. -/
theorem isDeletionCode_of_listPairwise
    {n t : Nat} {L : List (Word n)}
    (h : IsDeletionCodeList n t L) :
    IsDeletionCode n t L.toFinset := by
  intro u hu v hv huv
  have huL : u ∈ L := (List.mem_toFinset).mp hu
  have hvL : v ∈ L := (List.mem_toFinset).mp hv
  exact listPairwise_forall_mem_of_symmetric
    (fun a b hdisj => (disjoint_comm).mp hdisj) h huL hvL huv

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
