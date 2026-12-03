module


public import BinaryDeletionFormalization.Reduction
public import BinaryDeletionFormalization.CliqueSearch

@[expose] public section

namespace BinaryDeletion

open CliqueSearch

/-- Big-endian numerical encoding of a fixed-length binary string. -/
def binIndex (xs : List Bool) : Nat := (BitVec.ofBoolListBE xs).toNat

theorem binIndex_lt (xs : List Bool) : binIndex xs < 2 ^ xs.length :=
  (BitVec.ofBoolListBE xs).isLt

theorem binIndex_cons (a : Bool) (xs : List Bool) :
    binIndex (a :: xs) = (if a then 2 ^ xs.length else 0) + binIndex xs := by
  rw [binIndex, BitVec.ofBoolListBE, BitVec.toNat_cons', Nat.shiftLeft_eq]
  cases a <;> simp [binIndex]

theorem binIndex_injective_same_length {xs ys : List Bool}
    (hlen : xs.length = ys.length) (h : binIndex xs = binIndex ys) : xs = ys := by
  apply List.ext_getElem hlen
  intro i hix hiy
  have hx := BitVec.getMsbD_ofBoolListBE (bs := xs) (i := i)
  have hy := BitVec.getMsbD_ofBoolListBE (bs := ys) (i := i)
  simp only [List.getD, List.getElem?_eq_getElem hix, Option.getD_some] at hx
  simp only [List.getD, List.getElem?_eq_getElem hiy, Option.getD_some] at hy
  simp only [BitVec.getMsbD, BitVec.getLsbD, hix, hiy, decide_true, Bool.true_and] at hx hy
  change (binIndex xs).testBit (xs.length - 1 - i) = xs[i] at hx
  change (binIndex ys).testBit (ys.length - 1 - i) = ys[i] at hy
  rw [← hx, ← hy, hlen, h]

theorem wordFromNat_binIndex {n : Nat} (w : Word n) :
    wordFromNat n (binIndex (List.ofFn w)) = w := by
  funext i
  have h := BitVec.getMsbD_ofBoolListBE (bs := List.ofFn w) (i := i.val)
  have hi : i.val < (List.ofFn w).length := by simp
  simp only [List.getD, List.getElem?_eq_getElem hi, Option.getD_some] at h
  simpa [wordFromNat, binIndex, BitVec.getMsbD, BitVec.getLsbD, i.isLt] using h

/-- Bit j is set when the output word numbered j occurs as a subsequence. -/
def ballMask : List Bool → Nat → Nat
  | _, 0 => 1
  | [], _ + 1 => 0
  | a :: xs, k + 1 =>
    ballMask xs (k + 1) ||| (ballMask xs k <<< (if a then 2 ^ k else 0))

private theorem has_one (i : Nat) : Has 1 i ↔ i = 0 := by
  simpa only [single, Nat.one_shiftLeft, Nat.pow_zero] using (has_single (i := 0) (j := i))

private theorem binIndex_nil : binIndex [] = 0 := rfl

private theorem zero_spec (xs : List Bool) (i : Nat) :
    Has (ballMask xs 0) i ↔ ∃ ys, ys ∈ subsequencesOfLength xs 0 ∧ binIndex ys = i := by
  cases xs <;>
    simp only [ballMask, subsequencesOfLength, has_one, Finset.mem_singleton,
      exists_eq_left, binIndex_nil] <;> exact eq_comm

theorem ballMask_spec (xs : List Bool) (k i : Nat) :
    Has (ballMask xs k) i ↔
      ∃ ys, ys ∈ subsequencesOfLength xs k ∧ binIndex ys = i := by
  induction xs generalizing k i with
  | nil =>
    cases k with
    | zero => exact zero_spec _ _
    | succ k => simp [ballMask, subsequencesOfLength, Has]
  | cons a xs ih =>
    cases k with
    | zero => exact zero_spec _ _
    | succ k =>
      let off : Nat := if a then 2 ^ k else 0
      change Has (ballMask xs (k + 1) ||| (ballMask xs k <<< off)) i ↔ _
      have hshift : Has (ballMask xs k <<< off) i ↔ off ≤ i ∧ Has (ballMask xs k) (i - off) := by
        simp [Has, Nat.testBit_shiftLeft]
      rw [has_cup, hshift, ih, ih]
      constructor
      · rintro (⟨y, hy, hidx⟩ | ⟨hle, ys, hys, hidx⟩)
        · exact ⟨y, Finset.mem_union_left _ hy, hidx⟩
        · have hsize := (mem_subsequencesOfLength_iff.mp hys).1
          refine ⟨a :: ys, Finset.mem_union_right _ (Finset.mem_image.mpr ⟨ys, hys, rfl⟩), ?_⟩
          rw [binIndex_cons, hsize]
          change off + binIndex ys = i
          omega
      · rintro ⟨y, hy, hidx⟩
        rcases Finset.mem_union.mp hy with hy | hy
        · exact Or.inl ⟨y, hy, hidx⟩
        · obtain ⟨ys, hys, rfl⟩ := Finset.mem_image.mp hy
          have hsize := (mem_subsequencesOfLength_iff.mp hys).1
          rw [binIndex_cons, hsize] at hidx
          change off + binIndex ys = i at hidx
          exact Or.inr ⟨by omega, ys, hys, by omega⟩

def wordBallMask (n t : Nat) (w : Word n) : Nat :=
  ballMask (List.ofFn w) (n - t)

theorem disjoint_wordBallMask {n t : Nat} {u v : Word n}
    (h : Disjoint (deletionBall n t u) (deletionBall n t v)) :
    wordBallMask n t u &&& wordBallMask n t v = 0 := by
  apply Nat.eq_of_testBit_eq
  intro i
  rw [Nat.zero_testBit]
  apply Bool.eq_false_iff.mpr
  intro hi
  obtain ⟨hu, hv⟩ := has_cap.mp hi
  obtain ⟨a, ha, hia⟩ := (ballMask_spec _ _ _).mp hu
  obtain ⟨b, hb, hib⟩ := (ballMask_spec _ _ _).mp hv
  have hlen := ((mem_deletionBall_iff.mp ha).1).trans ((mem_deletionBall_iff.mp hb).1).symm
  have he := binIndex_injective_same_length hlen (hia.trans hib.symm)
  exact Finset.disjoint_left.mp h ha (he ▸ hb)

/-- Produce a bit set by testing all indices less than the given limit. -/
def pack (pred : Nat → Bool) : Nat → Nat
  | 0 => 0
  | i + 1 => pack pred i ||| (if pred i then single i else 0)

theorem has_pack (pred : Nat → Bool) (n i : Nat) :
    Has (pack pred n) i ↔ i < n ∧ pred i = true := by
  induction n with
  | zero => simp [pack, Has]
  | succ n ih =>
    rw [pack, has_cup, ih]
    by_cases he : i = n
    · subst i
      by_cases h : pred n <;> simp [h, has_single, Has]
    · by_cases h : pred n
      · simp [h, has_single, he]
        omega
      · have h0 : ¬Has 0 i := by simp [Has]
        rw [ite_eq_right h, or_iff_left h0]
        constructor
        · exact fun ⟨hi, hp⟩ => ⟨by omega, hp⟩
        · exact fun ⟨hi, hp⟩ => ⟨by omega, hp⟩

end BinaryDeletion
