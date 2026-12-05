import BinaryDeletionFormalization.FrozenIncidence
import BinaryDeletionFormalization.Transpose64Data

namespace BinaryDeletion.FrozenIncidence
open CliqueSearch Transpose64

/-- Rows are deletion-ball masks; columns are owner masks. Each checked
transpose equality covers an entire 64-by-64 incidence block. -/
def packedMasks (mask order : Nat → Nat) (first outputBlock : Nat) : Nat :=
  packRows (fun k => mask (order (first+k)) >>> (64*outputBlock)) 64

def packedOwners (owner : Nat → Nat) (first outputBlock : Nat) : Nat :=
  packRows (fun j => owner (64*outputBlock+j) >>> first) 64

def transposeOK (mask order owner : Nat → Nat) (first outputBlock : Nat) : Bool :=
  transpose (packedMasks mask order first outputBlock) == packedOwners owner first outputBlock

theorem transposed_incidence {mask order owner : Nat → Nat} {first k o : Nat}
    (checked : transposeOK mask order owner first (o / 64) = true) (hk : k < 64) :
    Has (owner o) (first+k) ↔ Has (mask (order (first+k))) o := by
  have hc : o % 64 < 64 := Nat.mod_lt o (by decide)
  have e := Nat.div_add_mod o 64
  have h := transpose_bit (packedMasks mask order first (o / 64)) k (o % 64) hk hc
  have hEq : transpose (packedMasks mask order first (o / 64)) = packedOwners owner first (o / 64) :=
    of_decide_eq_true (by simpa [transposeOK] using checked)
  rw [hEq, packedOwners, packedMasks, has_cell _ _ _ _ hc hk, has_cell _ _ _ _ hk hc] at h
  simpa only [Has, Nat.testBit_shiftRight, e] using h

end BinaryDeletion.FrozenIncidence
