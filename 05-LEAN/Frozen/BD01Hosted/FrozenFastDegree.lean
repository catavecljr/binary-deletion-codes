import BinaryDeletionFormalization.FrozenDegree

namespace BinaryDeletion.FrozenFastDegree
open FrozenDegree

private theorem count_split (lo hi value : Nat) :
    bitCount (lo + hi) value = bitCount lo value + bitCount hi (value >>> lo) := by
  have shifted : (value >>> lo).testBit = fun j => value.testBit (lo + j) := by
    funext j
    exact Nat.testBit_shiftRight value
  simp only [bitCount, List.range_add, List.countP_append, List.countP_map,
    Function.comp_def, shifted]

private theorem count_mod (width value : Nat) :
    bitCount width (value % 2 ^ width) = bitCount width value := by
  unfold bitCount
  apply List.countP_congr
  intro j hj
  simp [Nat.testBit_mod_two_pow, List.mem_range.mp hj]

-- Entry b of this lookup is the population count of the 8-bit word b.
private def lookup : Nat := 0x8776766576656554766565546554544376656554655454436554544354434332766565546554544365545443544343326554544354434332544343324332322176656554655454436554544354434332655454435443433254434332433232216554544354434332544343324332322154434332433232214332322132212110

def byteCount (x : Nat) : Nat := (lookup >>> (4 * x)) &&& 15

private theorem lookupAudit :
    (List.range 256).all (fun n => byteCount n == bitCount 8 n) = true := by
  decide +kernel

private theorem byte_correct (x : Nat) : byteCount (x % 256) = bitCount 8 x := by
  have h := List.all_eq_true.mp lookupAudit (x % 256)
    (List.mem_range.mpr (Nat.mod_lt _ (by decide)))
  rw [beq_iff_eq] at h
  exact h.trans (count_mod 8 x)

def countBytes : Nat → Nat → Nat
  | 0, _ => 0
  | n+1, x => byteCount (x % 256) + countBytes n (x >>> 8)

theorem countBytes_correct (n x : Nat) : countBytes n x = bitCount (8*n) x := by
  induction n generalizing x with
  | zero => simp [countBytes, bitCount]
  | succ n ih =>
    rw [countBytes, byte_correct, ih]
    have e : 8*(n+1) = 8 + 8*n := by omega
    rw [e, count_split]

def count (width value : Nat) : Nat :=
  let bytes := width / 8
  countBytes bytes value + bitCount (width % 8) (value >>> (8*bytes))

theorem count_correct (width value : Nat) : count width value = bitCount width value := by
  dsimp only [count]
  rw [countBytes_correct]
  conv => rhs; rw [← Nat.mod_add_div width 8, Nat.add_comm]
  rw [count_split]

theorem degree_checked {size i : Nat} {row degree : Nat → Nat}
    (ok : count size (row i) = degree i) :
    FrozenGraphCertificate.checkDegree row degree size i = true := by
  rw [count_correct] at ok
  exact decide_eq_true ok.symm

end BinaryDeletion.FrozenFastDegree
