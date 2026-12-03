module


public import Mathlib.Data.Finset.Card
public import Mathlib.Data.Finset.Image
public import Init.Data.Nat.Bitwise.Lemmas

@[expose] public section

namespace BinaryDeletion.CliqueSearch

/-- Membership in a finite set represented by the one bits of a natural number. -/
abbrev Has (mask i : Nat) : Prop := mask.testBit i = true

def Covers (mask : Nat) (C : Finset Nat) : Prop := ∀ i ∈ C, Has mask i

def Clique (rows : Nat → Nat) (C : Finset Nat) : Prop :=
  ∀ i ∈ C, ∀ j ∈ C, i ≠ j → Has (rows i) j

def diff (p q : Nat) : Nat := p ^^^ (p &&& q)

theorem has_diff {p q i : Nat} : Has (diff p q) i ↔ Has p i ∧ ¬Has q i := by
  unfold Has diff
  rw [Nat.testBit_xor, Nat.testBit_and]
  cases p.testBit i <;> cases q.testBit i <;> decide

theorem has_cap {p q i : Nat} : Has (p &&& q) i ↔ Has p i ∧ Has q i := by
  simp [Has]

theorem has_cup {p q i : Nat} : Has (p ||| q) i ↔ Has p i ∨ Has q i := by
  simp [Has]

def single (i : Nat) : Nat := 1 <<< i

theorem has_single {i j : Nat} : Has (single i) j ↔ j = i := by
  simp [Has, single, Nat.one_shiftLeft, Nat.testBit_two_pow, eq_comm]

theorem has_log2 {p : Nat} (hp : p ≠ 0) : Has p p.log2 :=
  Nat.testBit_log2 hp

/-- Find a candidate bit by bisection in the 4096-bit domain. Its membership
is checked before use, so it is valid to fall back to log2 at any width. -/
def highestWithin : Nat → Nat → Nat
  | 0, _ => 0
  | fuel + 1, p =>
    let half := 1 <<< fuel
    let upper := p >>> half
    if upper = 0 then highestWithin fuel p
    else half + highestWithin fuel upper

def pivot (p : Nat) : Nat :=
  let v := highestWithin 12 p
  if p.testBit v then v else p.log2

theorem has_pivot {p : Nat} (hp : p ≠ 0) : Has p (pivot p) := by
  by_cases hv : p.testBit (highestWithin 12 p) = true
  · unfold Has; simpa only [pivot, ite_eq_left hv] using hv
  · simpa [pivot, hv] using has_log2 hp

theorem covers_mono {p : Nat} {A B : Finset Nat} (h : Covers p B) (hs : A ⊆ B) :
    Covers p A := fun i hi => h i (hs hi)

theorem clique_mono {rows : Nat → Nat} {A B : Finset Nat} (h : Clique rows B)
    (hs : A ⊆ B) : Clique rows A :=
  fun i hi j hj ne => h i (hs hi) j (hs hj) ne

/-- Greedily pick an independent class, removing neighbours of each added vertex. -/
def color (rows : Nat → Nat) : Nat → Nat → Nat
  | 0, _ => 0
  | fuel + 1, p =>
    if p = 0 then 0
    else
      let v := pivot p
      single v ||| color rows fuel (diff (diff p (single v)) (rows v))

theorem color_subset (rows : Nat → Nat) (fuel p i : Nat) :
    Has (color rows fuel p) i → Has p i := by
  induction fuel generalizing p with
  | zero => simp [color, Has]
  | succ fuel ih =>
    rw [color]
    split
    · simp [Has]
    · intro h
      rcases has_cup.mp h with h | h
      · rw [has_single.mp h]
        exact has_pivot ‹p ≠ 0›
      · exact (has_diff.mp (has_diff.mp (ih _ h)).1).1

/-- Every clique uses at most one vertex from a greedy colour class. -/
theorem color_card (rows : Nat → Nat) (fuel p : Nat) (C : Finset Nat)
    (hh : Covers (color rows fuel p) C) (hc : Clique rows C) : C.card ≤ 1 := by
  induction fuel generalizing p with
  | zero =>
    apply Finset.card_le_one.mpr
    intro i hi
    exact False.elim (by simpa [color, Has] using hh i hi)
  | succ fuel ih =>
    rw [color] at hh
    split at hh
    · apply Finset.card_le_one.mpr
      intro i hi
      exact False.elim (by simpa [Has] using hh i hi)
    · let v := pivot p
      by_cases hv : v ∈ C
      · apply Finset.card_le_one.mpr
        intro i hi j hj
        have only (a : Nat) (ha : a ∈ C) : a = v := by
          rcases has_cup.mp (hh a ha) with h | h
          · exact has_single.mp h
          · have hs := color_subset rows fuel _ a h
            have hb := has_diff.mp hs
            have hne : v ≠ a := fun e => (has_diff.mp hb.1).2 (e ▸ has_single.mpr rfl)
            exact False.elim (hb.2 (hc v hv a ha hne))
        exact (only i hi).trans (only j hj).symm
      · apply ih (diff (diff p (single v)) (rows v)) ?_
        intro i hi
        rcases has_cup.mp (hh i hi) with h | h
        · exact False.elim (hv (Eq.mp (congrArg (fun a => a ∈ C) (show i = v from has_single.mp h)) hi))
        · exact h

/-- After assigning up to k independent classes, return the uncovered vertices. -/
def uncovered (rows : Nat → Nat) (width : Nat) : Nat → Nat → Nat
  | 0, p => p
  | k + 1, p => uncovered rows width k (diff p (color rows width p))

theorem color_bound (rows : Nat → Nat) (width k p : Nat) (C : Finset Nat)
    (hp : Covers p C) (hc : Clique rows C)
    (havoid : ∀ i ∈ C, ¬Has (uncovered rows width k p) i) : C.card ≤ k := by
  induction k generalizing p C with
  | zero =>
    have hEmpty : C = ∅ := Finset.eq_empty_iff_forall_notMem.mpr (fun i hi => havoid i hi (hp i hi))
    simp [hEmpty]
  | succ k ih =>
    let c := color rows width p
    let Covered := C.filter (fun v => Has c v)
    let Rest := C.filter (fun v => ¬Has c v)
    have hcovered : Covered.card ≤ 1 :=
      color_card rows width p Covered (fun i hi => (Finset.mem_filter.mp hi).2)
        (clique_mono hc (Finset.filter_subset _ _))
    have hrest : Rest.card ≤ k := by
      apply ih (diff p c) Rest
      · exact fun i hi => has_diff.mpr ⟨hp i (Finset.mem_filter.mp hi).1, (Finset.mem_filter.mp hi).2⟩
      · exact clique_mono hc (Finset.filter_subset _ _)
      · exact fun i hi => havoid i (Finset.mem_filter.mp hi).1
    have hsum : Covered.card + Rest.card = C.card :=
      Finset.card_filter_add_card_filter_not (s := C) (fun v => Has c v)
    omega

/-- Branch on vertices outside the bounded colour classes. Each recursive call
excludes cliques of one smaller size among neighbours of the chosen vertex. -/
def branch (rows : Nat → Nat) (rec : Nat → Bool) : Nat → Nat → Nat → Bool
  | 0, _, todo => todo == 0
  | fuel + 1, p, todo =>
    if todo = 0 then true
    else
      let v := pivot todo
      let p' := diff p (single v)
      rec (p' &&& rows v) && branch rows rec fuel p' (diff todo (single v))

theorem branch_sound (rows : Nat → Nat) (rec : Nat → Bool) (k : Nat)
    (hrec : ∀ p C, rec p = true → Covers p C → Clique rows C → C.card < k)
    (fuel p todo : Nat) (C : Finset Nat)
    (h : branch rows rec fuel p todo = true) (hp : Covers p C)
    (hc : Clique rows C) (hk : k + 1 ≤ C.card) :
    ∀ i ∈ C, ¬Has todo i := by
  induction fuel generalizing p todo with
  | zero =>
    have ht : todo = 0 := by simpa [branch] using h
    simp [ht, Has]
  | succ fuel ih =>
    rw [branch] at h
    split at h
    · simp [‹todo = 0›, Has]
    · obtain ⟨hfirst, hrest⟩ := Bool.and_eq_true_iff.mp h
      let v := pivot todo
      have hv : v ∉ C := by
        intro hv
        have hC' : Covers (diff p (single v) &&& rows v) (C.erase v) := by
          intro i hi
          obtain ⟨hne, hi⟩ := Finset.mem_erase.mp hi
          exact has_cap.mpr ⟨has_diff.mpr ⟨hp i hi, fun h => hne (has_single.mp h)⟩,
            hc v hv i hi (Ne.symm hne)⟩
        have hs := hrec _ _ hfirst hC' (clique_mono hc (Finset.erase_subset _ _))
        rw [Finset.card_erase_of_mem hv] at hs
        omega
      have hp' : Covers (diff p (single v)) C :=
        fun i hi => has_diff.mpr ⟨hp i hi, fun hs => hv (Eq.mp (congrArg (fun a => a ∈ C) (show i = v from has_single.mp hs)) hi)⟩
      have hnot := ih _ _ hrest hp'
      intro i hi hit
      exact hnot i hi (has_diff.mpr ⟨hit, fun hs => hv (Eq.mp (congrArg (fun a => a ∈ C) (show i = v from has_single.mp hs)) hi)⟩)

def check (rows : Nat → Nat) (width : Nat) : Nat → Nat → Bool
  | 0, _ => false
  | k + 1, p => branch rows (check rows width k) width p (uncovered rows width k p)

/-- If the finite search returns true then every clique in the mask is too small. -/
theorem check_sound (rows : Nat → Nat) (width k p : Nat) (C : Finset Nat)
    (h : check rows width k p = true) (hp : Covers p C) (hc : Clique rows C) :
    C.card < k := by
  induction k generalizing p C with
  | zero => simp [check] at h
  | succ k ih =>
    by_contra! hlarge
    have havoid := branch_sound rows (check rows width k) k ih width p
      (uncovered rows width k p) C h hp hc hlarge
    have hbound := color_bound rows width k p C hp hc havoid
    omega

end BinaryDeletion.CliqueSearch
