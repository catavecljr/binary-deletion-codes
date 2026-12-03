module

public import BinaryDeletionFormalization.FrozenGraphCertificate

@[expose] public section

namespace BinaryDeletion.FrozenDegree

/-- Reference sum of the low `width` bits used by the frozen graph checker. -/
def bitCount (width value : Nat) : Nat := (List.range width).countP value.testBit

private theorem bitCount_split (lo hi value : Nat) :
    bitCount (lo + hi) value = bitCount lo value + bitCount hi (value >>> lo) := by
  have shifted : (value >>> lo).testBit = fun j => value.testBit (lo + j) := by
    funext j
    exact Nat.testBit_shiftRight value
  simp only [bitCount, List.range_add, List.countP_append, List.countP_map,
    Function.comp_def, shifted]

private theorem bitCount_mod (width value : Nat) :
    bitCount width (value % 2 ^ width) = bitCount width value := by
  unfold bitCount
  apply List.countP_congr
  intro j hj
  simp [Nat.testBit_mod_two_pow, List.mem_range.mp hj]

/-- Count low bits in blocks. Entirely zero suffixes contribute nothing. -/
def chunkCount (width : Nat) (lookup : Nat → Nat) (tail : Nat) : Nat → Nat → Nat
  | 0, value => bitCount tail value
  | blocks + 1, value =>
    if value = 0 then 0 else
      lookup (value % 2 ^ width) + chunkCount width lookup tail blocks (value >>> width)

theorem chunkCount_correct (width : Nat) (lookup : Nat → Nat)
    (valid : ∀ v < 2 ^ width, lookup v = bitCount width v) (tail blocks value : Nat) :
    chunkCount width lookup tail blocks value = bitCount (width * blocks + tail) value := by
  induction blocks generalizing value with
  | zero => simp [chunkCount]
  | succ k ih =>
    by_cases hv : value = 0
    · have zeroBits : (0 : Nat).testBit = fun _ => false := by
        funext j
        simp
      simp [chunkCount, hv, bitCount, zeroBits]
    · rw [chunkCount, if_neg hv, valid _ (Nat.mod_lt _ (Nat.pow_pos (by decide))),
        bitCount_mod, ih, ← bitCount_split]
      rw [Nat.mul_succ]
      congr 1 <;> omega

def byteLookup (v : Nat) : Nat := (#[
  0, 1, 1, 2, 1, 2, 2, 3, 1, 2, 2, 3, 2, 3, 3, 4,
  1, 2, 2, 3, 2, 3, 3, 4, 2, 3, 3, 4, 3, 4, 4, 5,
  1, 2, 2, 3, 2, 3, 3, 4, 2, 3, 3, 4, 3, 4, 4, 5,
  2, 3, 3, 4, 3, 4, 4, 5, 3, 4, 4, 5, 4, 5, 5, 6,
  1, 2, 2, 3, 2, 3, 3, 4, 2, 3, 3, 4, 3, 4, 4, 5,
  2, 3, 3, 4, 3, 4, 4, 5, 3, 4, 4, 5, 4, 5, 5, 6,
  2, 3, 3, 4, 3, 4, 4, 5, 3, 4, 4, 5, 4, 5, 5, 6,
  3, 4, 4, 5, 4, 5, 5, 6, 4, 5, 5, 6, 5, 6, 6, 7,
  1, 2, 2, 3, 2, 3, 3, 4, 2, 3, 3, 4, 3, 4, 4, 5,
  2, 3, 3, 4, 3, 4, 4, 5, 3, 4, 4, 5, 4, 5, 5, 6,
  2, 3, 3, 4, 3, 4, 4, 5, 3, 4, 4, 5, 4, 5, 5, 6,
  3, 4, 4, 5, 4, 5, 5, 6, 4, 5, 5, 6, 5, 6, 6, 7,
  2, 3, 3, 4, 3, 4, 4, 5, 3, 4, 4, 5, 4, 5, 5, 6,
  3, 4, 4, 5, 4, 5, 5, 6, 4, 5, 5, 6, 5, 6, 6, 7,
  3, 4, 4, 5, 4, 5, 5, 6, 4, 5, 5, 6, 5, 6, 6, 7,
  4, 5, 5, 6, 5, 6, 6, 7, 5, 6, 6, 7, 6, 7, 7, 8] : Array Nat)[v]?.getD 0

set_option maxHeartbeats 0 in
set_option maxRecDepth 4096 in
private theorem byteLookup_correct (v : Nat) (h : v < 256) :
    byteLookup v = bitCount 8 v := by
  have bytes : ∀ i : Fin 256, byteLookup i.val = bitCount 8 i.val := by decide +kernel
  exact bytes ⟨v, h⟩

def wordCount := chunkCount 8 byteLookup 0 8

private theorem wordCount_correct (v : Nat) : wordCount v = bitCount 64 v :=
  chunkCount_correct 8 byteLookup byteLookup_correct 0 8 v

/-- A frozen BD-04 row contains 147 full 64-bit words and a 30-bit suffix. -/
def count9438 := chunkCount 64 wordCount 30 147

theorem count9438_correct (v : Nat) : count9438 v = bitCount 9438 v :=
  chunkCount_correct 64 wordCount (fun v _ => wordCount_correct v) 30 147 v

theorem checkDegree_of_count {row degree : Nat → Nat} {i : Nat}
    (h : degree i = count9438 (row i)) :
    FrozenGraphCertificate.checkDegree row degree 9438 i = true := by
  unfold FrozenGraphCertificate.checkDegree
  apply decide_eq_true
  exact h.trans (count9438_correct _)

end BinaryDeletion.FrozenDegree
