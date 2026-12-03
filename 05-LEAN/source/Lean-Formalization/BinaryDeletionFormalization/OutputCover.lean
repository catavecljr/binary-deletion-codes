module

public import BinaryDeletionFormalization.BallDP
public import Mathlib.Algebra.Order.BigOperators.Group.Finset

@[expose] public section

namespace BinaryDeletion.OutputCover

open CliqueSearch
open scoped BigOperators

/-- Any two balls accepted by one class share an output. -/
inductive Colour where
  | output (i : Nat)
  | majority (i j k : Nat)

def accepts (b : Nat) : Colour → Bool
  | .output i => b.testBit i
  | .majority i j k =>
      (b.testBit i && b.testBit j) || (b.testBit i && b.testBit k) ||
        (b.testBit j && b.testBit k)

theorem accepted_intersect {c : Colour} {a b : Nat}
    (ha : accepts a c = true) (hb : accepts b c = true) : a &&& b ≠ 0 := by
  rintro h
  have no (i : Nat) (ia : Has a i) (ib : Has b i) : False := by
    have hi : Has (a &&& b) i := has_cap.mpr ⟨ia, ib⟩
    simp [h, Has] at hi
  cases c with
  | output i => exact no i ha hb
  | majority i j k =>
    simp only [accepts, Bool.or_eq_true, Bool.and_eq_true] at ha hb
    rcases ha with (⟨ai, aj⟩ | ⟨ai, ak⟩) | ⟨aj, ak⟩ <;>
      rcases hb with (⟨bi, bj⟩ | ⟨bi, bk⟩) | ⟨bj, bk⟩ <;>
      first | exact no i ai bi | exact no j aj bj | exact no k ak bk

abbrev Palette := List (Colour × Nat)

def score (b : Nat) : Palette → Nat
  | [] => 0
  | (c, weight) :: next => (if accepts b c then weight else 0) + score b next

def total : Palette → Nat
  | [] => 0
  | (_, weight) :: next => weight + total next

private theorem mass_bound {α : Type} (S : Finset α) (ball : α → Nat)
    (hd : ∀ a ∈ S, ∀ b ∈ S, a ≠ b → ball a &&& ball b = 0)
    (p : Palette) : ∑ a ∈ S, score (ball a) p ≤ total p := by
  induction p with
  | nil => simp [score, total]
  | cons item tail ih =>
    obtain ⟨c, weight⟩ := item
    simp only [score, total, Finset.sum_add_distrib]
    apply Nat.add_le_add ?_ ih
    classical
    rw [← Finset.sum_filter]
    have hcard : (S.filter (fun a => accepts (ball a) c = true)).card ≤ 1 := by
      rw [Finset.card_le_one]
      intro a ha b hb
      obtain ⟨haS, ha⟩ := Finset.mem_filter.mp ha
      obtain ⟨hbS, hb⟩ := Finset.mem_filter.mp hb
      by_contra hne
      exact (accepted_intersect ha hb) (hd a haS b hbS hne)
    simpa using Nat.mul_le_mul_right weight hcard

theorem card_lt {α : Type} (S : Finset α) (ball : α → Nat) (p : Palette) {unit k : Nat}
    (hd : ∀ a ∈ S, ∀ b ∈ S, a ≠ b → ball a &&& ball b = 0)
    (hs : ∀ a ∈ S, unit ≤ score (ball a) p) (ht : total p < k * unit) : S.card < k := by
  by_contra! hk
  have hm := Nat.mul_le_mul_right unit hk
  have hsum : S.card * unit ≤ ∑ a ∈ S, score (ball a) p := by
    simpa using Finset.sum_le_sum (s := S) hs
  exact (Nat.not_lt_of_ge (hm.trans (hsum.trans (mass_bound S ball hd p)))) ht

def fastMask (n t w : Nat) : Nat :=
  BD01.rowAt (BD01.ballRow (List.ofFn (wordFromNat n w))) (n - t)

theorem fastMask_correct (n t w : Nat) :
    fastMask n t w = wordBallMask n t (wordFromNat n w) := BD01.ballRow_spec _ _

def qualifies (n t : Nat) (p : Palette) (unit w : Nat) : Bool :=
  let b := fastMask n t w
  b.testBit 0 || b.testBit (2 ^ (n - t) - 1) || decide (unit ≤ score b p)

theorem noBallClique {n t k unit : Nat} (p : Palette)
    (hzero : binIndex (zeroOutput n t) = 0)
    (hone : binIndex (oneOutput n t) = 2 ^ (n - t) - 1)
    (hcheck : ∀ w < 2 ^ n, qualifies n t p unit w = true)
    (ht : total p < k * unit) : NoBallClique n t k := by
  classical
  intro S hS
  have words (b : {b // b ∈ S}) : ∃ w : Word n,
      deletionBall n t w = b.val ∧ zeroOutput n t ∉ b.val ∧ oneOutput n t ∉ b.val := by
    obtain ⟨hb, hz, ho⟩ := Finset.mem_filter.mp (hS.1 b.property)
    obtain ⟨w, _, hw⟩ := Finset.mem_image.mp hb
    exact ⟨w, hw, hz, ho⟩
  choose f hf hz ho using words
  rw [← Finset.card_attach]
  apply card_lt S.attach (fun b => wordBallMask n t (f b)) p ?_ ?_ ht
  · intro a _ b _ hne
    apply disjoint_wordBallMask
    rw [hf a, hf b]
    exact hS.2 a.property b.property (fun h => hne (Subtype.ext h))
  · intro b _
    let w := f b
    let i := binIndex (List.ofFn w)
    have hi : i < 2 ^ n := by simpa [i] using binIndex_lt (List.ofFn w)
    have hw : wordFromNat n i = w := wordFromNat_binIndex w
    have hnot (ys : List Bool) (hlen : ys.length = n - t)
        (hmem : ys ∉ b.val) : ¬Has (wordBallMask n t w) (binIndex ys) := by
      intro h
      obtain ⟨zs, hzs, hi⟩ := (ballMask_spec (List.ofFn w) (n - t) (binIndex ys)).mp h
      have hEq := binIndex_injective_same_length
        ((mem_subsequencesOfLength_iff.mp hzs).1.trans hlen.symm) hi
      apply hmem
      rw [← hf b, ← hEq]
      exact hzs
    have hz' : (wordBallMask n t w).testBit 0 = false := by
      rw [← hzero]
      exact Bool.eq_false_iff.mpr (hnot (zeroOutput n t) (by simp [zeroOutput]) (hz b))
    have ho' : (wordBallMask n t w).testBit (2 ^ (n - t) - 1) = false := by
      rw [← hone]
      exact Bool.eq_false_iff.mpr (hnot (oneOutput n t) (by simp [oneOutput]) (ho b))
    have hc := hcheck i hi
    simpa [qualifies, fastMask_correct, hw, hz', ho'] using hc

end BinaryDeletion.OutputCover
