module

public import BinaryDeletionFormalization.ResidualModel
public import BinaryDeletionFormalization.BD01Certificate

@[expose] public section

namespace BinaryDeletion.Residual

open CliqueSearch
open BD01 (Colour NoCliqueTree verticesMask has_verticesMask)

def colourMask (m : Model) : Colour → Nat
  | .output o => m.owner o
  | .majority a b c =>
    (m.owner a &&& m.owner b) ||| ((m.owner a &&& m.owner c) ||| (m.owner b &&& m.owner c))
  | .explicit vs => verticesMask vs

def colourOK (m : Model) (retained : Nat) : Colour → Bool
  | .output o => decide (o < 2 ^ retained)
  | .majority a b c => decide (a < 2 ^ retained) && decide (b < 2 ^ retained) && decide (c < 2 ^ retained)
  | .explicit vs =>
    if vs.length ≤ 32 then
      vs.all fun v => vs.all fun u => v == u || decide ((ball m v &&& ball m u) ≠ 0)
    else
      let all := verticesMask vs
      vs.all fun v => diff all (blockers m.owner retained 0 (ball m v)) == 0

theorem colour_intersects {n t : Nat} {m : Model} (hm : Valid n t m) (c : Colour)
    (hc : colourOK m (n - t) c = true) {v u : Nat} (hne : v ≠ u)
    (hv : Has (colourMask m c) v) (hu : Has (colourMask m c) u) : ball m v &&& ball m u ≠ 0 := by
  have shared (o : Nat) (ho : o < 2 ^ (n - t)) (hvo : Has (m.owner o) v) (huo : Has (m.owner o) u) :
      ball m v &&& ball m u ≠ 0 := by
    intro h
    have hbit := has_cap.mpr ⟨owner_sound hm ho hvo, owner_sound hm ho huo⟩
    simp [h, Has] at hbit
  cases c with
  | output o => exact shared o (of_decide_eq_true hc) hv hu
  | majority a b c =>
    have hRange : (a < 2 ^ (n - t) ∧ b < 2 ^ (n - t)) ∧ c < 2 ^ (n - t) := by
      simpa [colourOK] using hc
    simp only [colourMask, has_cup, has_cap] at hv hu
    rcases hv with ⟨va, vb⟩ | ⟨va, vc⟩ | ⟨vb, vc⟩ <;>
      rcases hu with ⟨ua, ub⟩ | ⟨ua, uc⟩ | ⟨ub, uc⟩ <;>
      first | exact shared a hRange.1.1 va ua | exact shared b hRange.1.2 vb ub |
        exact shared c hRange.2 vc uc
  | explicit vs =>
    have hvm := (has_verticesMask vs v).mp hv
    have hum := (has_verticesMask vs u).mp hu
    by_cases hs : vs.length ≤ 32
    · simp only [colourOK, ite_eq_left hs] at hc
      have h := List.all_eq_true.mp (List.all_eq_true.mp hc v hvm) u hum
      simpa [hne] using h
    · simp only [colourOK, ite_eq_right hs] at hc
      have hdiff := beq_iff_eq.mp ((List.all_eq_true.mp hc) v hvm)
      have hb : Has (blockers m.owner (n - t) 0 (ball m v)) u := by
        by_contra hn
        have hbad := has_diff.mpr ⟨hu, hn⟩
        simp only [colourMask, hdiff] at hbad
        simp [Has] at hbad
      obtain ⟨j, hj, hvj, huj⟩ := blocker_sound _ _ _ _ _ hb
      intro hzero
      have hbit := has_cap.mpr ⟨hvj, owner_sound hm hj (by simpa using huj)⟩
      simp [hzero, Has] at hbit

def coloursMask (m : Model) : List Colour → Nat
  | [] => 0
  | col :: cols => colourMask m col ||| coloursMask m cols

theorem colours_card {n t : Nat} {m : Model} (hm : Valid n t m) (cols : List Colour) (C : Finset Nat)
    (hcols : (cols.all (colourOK m (n - t))) = true)
    (hp : Covers (coloursMask m cols) C) (hc : Packing m C) : C.card ≤ cols.length := by
  induction cols generalizing C with
  | nil =>
    have h : C = ∅ := Finset.eq_empty_iff_forall_notMem.mpr (fun v hv => by
      have he := hp v hv
      simp [coloursMask, Has] at he)
    simp [h]
  | cons col cols ih =>
    obtain ⟨hcol, htail⟩ := Bool.and_eq_true_iff.mp hcols
    let first := C.filter (fun v => Has (colourMask m col) v)
    let rest := C.filter (fun v => ¬Has (colourMask m col) v)
    have hfirst : first.card ≤ 1 := by
      apply Finset.card_le_one.mpr
      intro i hi j hj
      obtain ⟨hi, hcolI⟩ := Finset.mem_filter.mp hi
      obtain ⟨hj, hcolJ⟩ := Finset.mem_filter.mp hj
      by_contra hne
      exact colour_intersects hm col hcol hne hcolI hcolJ (hc i hi j hj hne)
    have hrest : rest.card ≤ cols.length := by
      apply ih rest htail ?_ (packing_mono hc (Finset.filter_subset _ _))
      intro i hi
      obtain ⟨hi, hNot⟩ := Finset.mem_filter.mp hi
      exact (has_cup.mp (hp i hi)).resolve_left hNot
    have hsum : first.card + rest.card = C.card :=
      Finset.card_filter_add_card_filter_not (s := C) (fun v => Has (colourMask m col) v)
    simp only [List.length_cons]
    omega

def checkChildren (m : Model) (retained : Nat) (rec : Nat → NoCliqueTree → Bool) :
    Nat → Nat → List (Nat × NoCliqueTree) → Bool
  | _, pending, [] => pending == 0
  | p, pending, (v, child) :: children =>
    let p' := diff p (single v)
    pending.testBit v && rec (p' &&& neighbours m retained v) child &&
      checkChildren m retained rec p' (diff pending (single v)) children

def checkTree (m : Model) (retained : Nat) : Nat → Nat → NoCliqueTree → Bool
  | 0, _, _ => false
  | k + 1, p, .node cols children =>
    decide (cols.length ≤ k) && cols.all (colourOK m retained) &&
      checkChildren m retained (checkTree m retained k) p (diff p (coloursMask m cols)) children

def Bound (m : Model) (k p : Nat) : Prop :=
  ∀ C, Covers (active m) C → Covers p C → Packing m C → C.card < k

theorem children_cover {n t : Nat} {m : Model} (hm : Valid n t m) (rec : Nat → NoCliqueTree → Bool) (k : Nat)
    (hrec : ∀ p tree, rec p tree = true → Bound m k p)
    (p pending : Nat) (children : List (Nat × NoCliqueTree)) (C : Finset Nat)
    (h : checkChildren m (n - t) rec p pending children = true)
    (ha : Covers (active m) C) (hp : Covers p C) (hc : Packing m C) (hk : k + 1 ≤ C.card) :
    ∀ v ∈ C, ¬Has pending v := by
  induction children generalizing p pending with
  | nil =>
    have he : pending = 0 := beq_iff_eq.mp h
    simp [he, Has]
  | cons head tail ih =>
    obtain ⟨v, child⟩ := head
    change (pending.testBit v && rec (diff p (single v) &&& neighbours m (n - t) v) child &&
      checkChildren m (n - t) rec (diff p (single v)) (diff pending (single v)) tail) = true at h
    have htail := (Bool.and_eq_true_iff.mp h).2
    have hchild := (Bool.and_eq_true_iff.mp (Bool.and_eq_true_iff.mp h).1).2
    have hv : v ∉ C := by
      intro hx
      have hp' : Covers (diff p (single v) &&& neighbours m (n - t) v) (C.erase v) := by
        intro i hi
        obtain ⟨hne, hi⟩ := Finset.mem_erase.mp hi
        exact has_cap.mpr ⟨has_diff.mpr ⟨hp i hi, fun hb => hne (has_single.mp hb)⟩,
          neighbour_of_disjoint hm (ha i hi) (hc v hx i hi (Ne.symm hne))⟩
      have he := hrec _ child hchild _ (covers_mono ha (Finset.erase_subset _ _))
        hp' (packing_mono hc (Finset.erase_subset _ _))
      rw [Finset.card_erase_of_mem hx] at he
      omega
    have hp' : Covers (diff p (single v)) C := by
      intro i hi
      refine has_diff.mpr ⟨hp i hi, fun he => hv ?_⟩
      simpa only [← has_single.mp he] using hi
    intro i hi hb
    exact ih _ _ htail hp' i hi (has_diff.mpr ⟨hb, fun he => hv (by simpa only [← has_single.mp he] using hi)⟩)

theorem checkTree_sound {n t : Nat} {m : Model} (hm : Valid n t m) (k p : Nat) (tree : NoCliqueTree)
    (h : checkTree m (n - t) k p tree = true) : Bound m k p := by
  induction k generalizing p tree with
  | zero => simp [checkTree] at h
  | succ k ih =>
    intro C ha hp hc
    cases tree with
    | node cols children =>
      change (decide (cols.length ≤ k) && cols.all (colourOK m (n - t)) &&
        checkChildren m (n - t) (checkTree m (n - t) k) p (diff p (coloursMask m cols)) children) = true at h
      have hchildren := (Bool.and_eq_true_iff.mp h).2
      have hprefix := Bool.and_eq_true_iff.mp (Bool.and_eq_true_iff.mp h).1
      by_contra! hlarge
      have hcover := children_cover hm _ k ih p (diff p (coloursMask m cols)) children C
        hchildren ha hp hc hlarge
      have hCol : Covers (coloursMask m cols) C := by
        intro v hv
        by_contra he
        exact hcover v hv (has_diff.mpr ⟨hp v hv, he⟩)
      have hcount := colours_card hm cols C hprefix.2 hCol hc
      have hn : cols.length ≤ k := of_decide_eq_true hprefix.1
      omega

def Checks (m : Model) (retained k p todo : Nat) (vs : List Nat) : Prop :=
  ∀ v ∈ vs, Bound m k (branchPool (neighbours m retained) p todo v)

theorem checksNil (m : Model) (retained k p todo : Nat) : Checks m retained k p todo [] :=
  fun _ h => by simp at h

theorem checksCons {m : Model} {retained k p todo v : Nat} {vs : List Nat}
    (h : Bound m k (branchPool (neighbours m retained) p todo v)) (hs : Checks m retained k p todo vs) :
    Checks m retained k p todo (v :: vs) := by
  intro i hi
  rcases List.mem_cons.mp hi with rfl | hi
  · exact h
  · exact hs i hi

theorem checksAppend {m : Model} {retained k p todo : Nat} {xs ys : List Nat}
    (hx : Checks m retained k p todo xs) (hy : Checks m retained k p todo ys) :
    Checks m retained k p todo (xs ++ ys) := by
  intro i hi
  rcases List.mem_append.mp hi with h | h
  · exact hx i h
  · exact hy i h

theorem boundFromChildren {n t : Nat} {m : Model} (hm : Valid n t m) {p todo k : Nat}
    {classes : List Colour} (hLength : classes.length ≤ k)
    (hValid : classes.all (colourOK m (n - t)) = true)
    (hCovered : diff (diff p todo) (coloursMask m classes) = 0)
    {vs : List Nat} (hTodo : verticesMask vs = todo) (hBranches : Checks m (n - t) k p todo vs) :
    Bound m (k + 1) p := by
  intro C ha hp hc
  by_contra! hlarge
  let R := C.filter (fun v => Has todo v)
  by_cases hR : R.Nonempty
  · obtain ⟨hv, hvt⟩ := Finset.mem_filter.mp (Finset.max'_mem R hR)
    let v := R.max' hR
    have hp' : Covers (branchPool (neighbours m (n - t)) p todo v) (C.erase v) := by
      intro i hi
      obtain ⟨hne, hi⟩ := Finset.mem_erase.mp hi
      apply has_cap.mpr
      refine ⟨has_diff.mpr ⟨hp i hi, ?_⟩, neighbour_of_disjoint hm (ha i hi) (hc v hv i hi hne.symm)⟩
      intro hbad
      obtain ⟨hit, hin⟩ := has_diff.mp hbad
      have hiR : i ∈ R := Finset.mem_filter.mpr ⟨hi, hit⟩
      have hle : i ≤ v := Finset.le_max' R i hiR
      exact hin ((has_below _ _).mpr (lt_of_le_of_ne hle hne))
    have h := hBranches v ((has_verticesMask vs v).mp (hTodo.symm ▸ hvt)) _
      (covers_mono ha (Finset.erase_subset _ _)) hp' (packing_mono hc (Finset.erase_subset _ _))
    rw [Finset.card_erase_of_mem hv] at h
    omega
  · have hC : Covers (coloursMask m classes) C := by
      intro i hi
      by_contra he
      have ha' : ¬Has todo i := fun h => hR ⟨i, Finset.mem_filter.mpr ⟨hi, h⟩⟩
      have hz : Has (diff (diff p todo) (coloursMask m classes)) i :=
        has_diff.mpr ⟨has_diff.mpr ⟨hp i hi, ha'⟩, he⟩
      simp [hCovered, Has] at hz
    exact (Nat.not_le_of_gt (Nat.lt_succ_of_le ((colours_card hm classes C hValid hC hc).trans hLength))) hlarge

end BinaryDeletion.Residual
