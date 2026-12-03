module


public import BinaryDeletionFormalization.CliqueSearch
public import Mathlib.Data.Finset.Max

@[expose] public section

namespace BinaryDeletion.CliqueSearch

def below (v : Nat) : Nat := 2 ^ v - 1

theorem has_below (v i : Nat) : Has (below v) i ↔ i < v := by
  simp [Has, below]

/-- Use the greatest chosen word outside the colouring prefix as the
branch witness. Delete that word and all greater uncovered words. -/
def branchPool (rows : Nat → Nat) (p todo v : Nat) : Nat :=
  diff p (diff todo (below v)) &&& rows v

theorem split_of_bound (rows : Nat → Nat) (k p todo : Nat)
    (hcover : ∀ C, Covers p C → Clique rows C → (∀ i ∈ C, ¬Has todo i) → C.card ≤ k)
    (hbranches : ∀ v, Has p v → Has todo v →
      ∀ C, Covers (branchPool rows p todo v) C → Clique rows C → C.card < k)
    (C : Finset Nat) (hp : Covers p C) (hc : Clique rows C) : C.card < k + 1 := by
  by_contra! hlarge
  let R := C.filter (fun v => Has todo v)
  by_cases hR : R.Nonempty
  · let v := R.max' hR
    have hvR : v ∈ R := Finset.max'_mem R hR
    obtain ⟨hv, hvt⟩ := Finset.mem_filter.mp hvR
    have hp' : Covers (branchPool rows p todo v) (C.erase v) := by
      intro i hi
      obtain ⟨hne, hi⟩ := Finset.mem_erase.mp hi
      apply has_cap.mpr
      refine ⟨has_diff.mpr ⟨hp i hi, ?_⟩, hc v hv i hi (Ne.symm hne)⟩
      intro hbad
      obtain ⟨hit, hin⟩ := has_diff.mp hbad
      have hiR : i ∈ R := Finset.mem_filter.mpr ⟨hi, hit⟩
      have hle : i ≤ v := Finset.le_max' R i hiR
      exact hin ((has_below _ _).mpr (lt_of_le_of_ne hle hne))
    have h := hbranches v (hp v hv) hvt _ hp' (clique_mono hc (Finset.erase_subset _ _))
    rw [Finset.card_erase_of_mem hv] at h
    omega
  · have hAvoid (i : Nat) (hi : i ∈ C) : ¬Has todo i := by
      intro hhit
      exact hR ⟨i, Finset.mem_filter.mpr ⟨hi, hhit⟩⟩
    have hh := hcover C hp hc hAvoid
    omega

theorem split_sound (rows : Nat → Nat) (width k p todo : Nat)
    (htodo : todo = uncovered rows width k p)
    (hbranches : ∀ v, Has p v → Has todo v →
      ∀ C, Covers (branchPool rows p todo v) C → Clique rows C → C.card < k)
    (C : Finset Nat) (hp : Covers p C) (hc : Clique rows C) : C.card < k + 1 := by
  refine split_of_bound rows k p todo ?_ hbranches C hp hc
  intro D hpD hcD hv
  exact color_bound rows width k p D hpD hcD (htodo ▸ hv)

end BinaryDeletion.CliqueSearch
