module


public import BinaryDeletionFormalization.Definitions

@[expose] public section

namespace BinaryDeletion

/-- The computed finite set enumerates exactly the subsequences of the given length. -/
theorem mem_subsequencesOfLength_iff {α : Type} [DecidableEq α]
    {xs ys : List α} {k : Nat} :
    ys ∈ subsequencesOfLength xs k ↔ ys.length = k ∧ ys.Sublist xs := by
  induction xs generalizing ys k with
  | nil => cases ys <;> cases k <;> simp [subsequencesOfLength]
  | cons a xs ih =>
    cases k with
    | zero => cases ys <;> simp [subsequencesOfLength]
    | succ k =>
      rw [subsequencesOfLength, Finset.mem_union, Finset.mem_image, ih]
      constructor
      · rintro (⟨hlen, hsub⟩ | ⟨zs, hzs, rfl⟩)
        · exact ⟨hlen, hsub.cons a⟩
        · obtain ⟨hlen, hsub⟩ := ih.mp hzs
          exact ⟨by simp [hlen], hsub.cons_cons a⟩
      · rintro ⟨hlen, hsub⟩
        cases hsub with
        | cons _ h => exact Or.inl ⟨hlen, h⟩
        | cons_cons _ h =>
          exact Or.inr ⟨_, ih.mpr ⟨by simpa using Nat.succ.inj hlen, h⟩, rfl⟩

theorem mem_deletionBall_iff {n t : Nat} {w : Word n} {ys : List Bool} :
    ys ∈ deletionBall n t w ↔ ys.length = n - t ∧ ys.Sublist (List.ofFn w) :=
  mem_subsequencesOfLength_iff

def IsDeletionCodeAtMost (n t : Nat) (C : Finset (Word n)) : Prop :=
  ∀ ⦃u⦄, u ∈ C → ∀ ⦃v⦄, v ∈ C → u ≠ v →
    ∀ y : List Bool, n - t ≤ y.length → y.Sublist (List.ofFn u) →
      y.Sublist (List.ofFn v) → False

theorem isDeletionCode_iff_atMost {n t : Nat} {C : Finset (Word n)} :
    IsDeletionCode n t C ↔ IsDeletionCodeAtMost n t C := by
  constructor
  · intro hc u hu v hv hne y hlen hyu hyv
    have hl : (y.take (n-t)).length = n-t := by
      rw [List.length_take, Nat.min_eq_left hlen]
    have hs := List.take_sublist (l := y) (i := n-t)
    exact Finset.disjoint_left.mp (hc hu hv hne)
      (mem_deletionBall_iff.mpr ⟨hl, hs.trans hyu⟩)
      (mem_deletionBall_iff.mpr ⟨hl, hs.trans hyv⟩)
  · intro hc u hu v hv hne
    apply Finset.disjoint_left.mpr
    intro y hyu hyv
    obtain ⟨hlen, hsubu⟩ := mem_deletionBall_iff.mp hyu
    exact hc hu hv hne y hlen.ge hsubu (mem_deletionBall_iff.mp hyv).2

theorem deletionBall_nonempty (n t : Nat) (w : Word n) :
    (deletionBall n t w).Nonempty := by
  refine ⟨(List.ofFn w).take (n-t), mem_deletionBall_iff.mpr ⟨?_, List.take_sublist _ _⟩⟩
  rw [List.length_take, List.length_ofFn, Nat.min_eq_left (Nat.sub_le _ _)]

/-- Within a valid code at most one word can produce a specified received sequence. -/
theorem card_filter_output_le_one {n t : Nat} {C : Finset (Word n)}
    (hc : IsDeletionCode n t C) (y : List Bool) :
    (C.filter fun x => y ∈ deletionBall n t x).card ≤ 1 := by
  apply Finset.card_le_one.mpr
  intro x hx z hz
  obtain ⟨hx, hyx⟩ := Finset.mem_filter.mp hx
  obtain ⟨hz, hyz⟩ := Finset.mem_filter.mp hz
  by_contra hne
  exact Finset.disjoint_left.mp (hc hx hz hne) hyx hyz

/-- Discarding words that can produce either constant output costs at most two words.
The remaining words inject into their deletion balls. -/
theorem code_card_le_of_noBallClique {n t k : Nat} {C : Finset (Word n)}
    (hc : IsDeletionCode n t C) (h : NoBallClique n t k) : C.card < k + 2 := by
  classical
  let Z := C.filter fun x => zeroOutput n t ∈ deletionBall n t x
  let O := C.filter fun x => oneOutput n t ∈ deletionBall n t x
  let R := C \ (Z ∪ O)
  have hR (x : Word n) (hx : x ∈ R) :
      x ∈ C ∧ zeroOutput n t ∉ deletionBall n t x ∧ oneOutput n t ∉ deletionBall n t x := by
    obtain ⟨hC, hbad⟩ := Finset.mem_sdiff.mp hx
    refine ⟨hC, ?_, ?_⟩
    · intro hX
      exact hbad (Finset.mem_union_left O (Finset.mem_filter.mpr ⟨hC, hX⟩))
    · intro hX
      exact hbad (Finset.mem_union_right Z (Finset.mem_filter.mpr ⟨hC, hX⟩))
  let S := R.image (deletionBall n t)
  have hS : IsBallClique n t S := by
    constructor
    · intro B hB
      obtain ⟨x, hx, rfl⟩ := Finset.mem_image.mp hB
      exact Finset.mem_filter.mpr
        ⟨Finset.mem_image.mpr ⟨x, Finset.mem_univ x, rfl⟩, (hR x hx).2⟩
    · intro A hA B hB hne
      obtain ⟨x, hx, rfl⟩ := Finset.mem_image.mp hA
      obtain ⟨y, hy, rfl⟩ := Finset.mem_image.mp hB
      exact hc (hR x hx).1 (hR y hy).1 (fun he => hne (congrArg (deletionBall n t) he))
  have hinj : Set.InjOn (deletionBall n t) ↑R := by
    intro x hx y hy he
    by_contra hne
    obtain ⟨out, ho⟩ := deletionBall_nonempty n t x
    exact Finset.disjoint_left.mp (hc (hR x hx).1 (hR y hy).1 hne) ho (he ▸ ho)
  have hcard : S.card = R.card := Finset.card_image_of_injOn hinj
  have hzz : Z.card ≤ 1 := card_filter_output_le_one hc _
  have hoo : O.card ≤ 1 := card_filter_output_le_one hc _
  have hbad : (Z ∪ O).card ≤ 2 := by
    have := Finset.card_union_le Z O
    omega
  have hCsub : C ⊆ R ∪ (Z ∪ O) := by
    intro x hx
    by_cases hx2 : x ∈ Z ∪ O
    · exact Finset.mem_union_right R hx2
    · exact Finset.mem_union_left (Z ∪ O) (Finset.mem_sdiff.mpr ⟨hx, hx2⟩)
  have hcCard := (Finset.card_le_card hCsub).trans (Finset.card_union_le R (Z ∪ O))
  have hLt := h S hS
  omega

end BinaryDeletion
