module


public import BinaryDeletionFormalization.BD01Model

@[expose] public section

namespace BinaryDeletion.BD01

open CliqueSearch

/-- Certified independent classes. A single shared output or two of three
outputs avoids checking every vertex of that class. -/
inductive Colour where
  | output (offset : Nat)
  | majority (a b c : Nat)
  | explicit (vertices : List Nat)

def verticesMask : List Nat → Nat
  | [] => 0
  | v :: vs => single v ||| verticesMask vs

theorem has_verticesMask (vs : List Nat) (i : Nat) : Has (verticesMask vs) i ↔ i ∈ vs := by
  induction vs with
  | nil => simp [verticesMask, Has]
  | cons v vs ih => simp only [verticesMask, has_cup, has_single, ih, List.mem_cons]

def colourMask (m : Model) : Colour → Nat
  | .output o => m.owner o
  | .majority a b c =>
    (m.owner a &&& m.owner b) ||| ((m.owner a &&& m.owner c) ||| (m.owner b &&& m.owner c))
  | .explicit vs => verticesMask vs

def colourOK (m : Model) : Colour → Bool
  | .output o => decide (o < 512)
  | .majority a b c => decide (a < 512) && decide (b < 512) && decide (c < 512)
  | .explicit vs =>
    let all := verticesMask vs
    vs.all fun v => (all &&& m.row v) == 0

theorem owner_blocks (m : Model) (b i k o : Nat) (h : o < k)
    (hb : Has b o) (hi : Has (m.owner o) i) : Has (blockers m b k) i := by
  induction k with
  | zero => omega
  | succ k ih =>
    apply has_cup.mpr
    by_cases ho : o = k
    · subst k
      exact Or.inr (by simpa only [ite_eq_left hb] using hi)
    · exact Or.inl (ih (by omega))

theorem owner_incompatible {m : Model} (hm : Valid m) {o i j : Nat}
    (ho : o < 512) (hi : Has (m.owner o) i) (hj : Has (m.owner o) j) :
    ¬Has (m.row i) j := by
  have hEq : m.owner o = expectedOwners m o := beq_iff_eq.mp (hm.owners o ho)
  have hPacked : Has (expectedOwners m o) i := by rw [← hEq]; exact hi
  obtain ⟨hiBound, hb⟩ := (has_pack (fun idx => (m.ball idx).testBit o) m.size i).mp hPacked
  have hRow : m.row i = expectedRow m i := beq_iff_eq.mp (hm.edges i hiBound)
  intro he
  have he' : Has (expectedRow m i) j := hRow ▸ he
  exact (has_diff.mp he').2 (owner_blocks m (m.ball i) j 512 o ho hb hj)

theorem colour_incompatible (m : Model) (hm : Valid m) (col : Colour)
    (hcol : colourOK m col = true) (i j : Nat)
    (hi : Has (colourMask m col) i) (hj : Has (colourMask m col) j) :
    ¬Has (m.row i) j := by
  cases col with
  | output o => exact owner_incompatible hm (of_decide_eq_true hcol) hi hj
  | majority a b c =>
    have habc : (a < 512 ∧ b < 512) ∧ c < 512 := by simpa [colourOK] using hcol
    simp only [colourMask, has_cup, has_cap] at hi hj
    rcases hi with ⟨hia, hib⟩ | ⟨hia, hic⟩ | ⟨hib, hic⟩ <;>
      rcases hj with ⟨hja, hjb⟩ | ⟨hja, hjc⟩ | ⟨hjb, hjc⟩
    all_goals first
      | exact owner_incompatible hm habc.1.1 hia hja
      | exact owner_incompatible hm habc.1.2 hib hjb
      | exact owner_incompatible hm habc.2 hic hjc
  | explicit vs =>
    have hi' : i ∈ vs := (has_verticesMask vs i).mp hi
    have hzero : verticesMask vs &&& m.row i = 0 :=
      beq_iff_eq.mp ((List.all_eq_true.mp hcol) i hi')
    intro he
    have h := has_cap.mpr ⟨hj, he⟩
    change Has (verticesMask vs &&& m.row i) j at h
    rw [hzero] at h
    simp [Has] at h

def coloursMask (m : Model) : List Colour → Nat
  | [] => 0
  | col :: cols => colourMask m col ||| coloursMask m cols

theorem colours_card (m : Model) (hm : Valid m) (cols : List Colour) (C : Finset Nat)
    (hcols : (cols.all (colourOK m)) = true)
    (hp : Covers (coloursMask m cols) C) (hc : Clique m.row C) :
    C.card ≤ cols.length := by
  induction cols generalizing C with
  | nil =>
    have h : C = ∅ := Finset.eq_empty_iff_forall_notMem.mpr (fun v hv => by
      have he := hp v hv
      simp [coloursMask, Has] at he)
    simp [h]
  | cons col cols ih =>
    obtain ⟨hcol, htail⟩ := Bool.and_eq_true_iff.mp hcols
    let InFirst := C.filter (fun v => Has (colourMask m col) v)
    let Outside := C.filter (fun v => ¬Has (colourMask m col) v)
    have hFirst : InFirst.card ≤ 1 := by
      apply Finset.card_le_one.mpr
      intro i hi j hj
      obtain ⟨hi, hcolI⟩ := Finset.mem_filter.mp hi
      obtain ⟨hj, hcolJ⟩ := Finset.mem_filter.mp hj
      by_contra hne
      exact colour_incompatible m hm col hcol i j hcolI hcolJ (hc i hi j hj hne)
    have hOutside : Outside.card ≤ cols.length := by
      apply ih Outside htail ?_ (clique_mono hc (Finset.filter_subset _ _))
      intro i hi
      obtain ⟨hi, hNot⟩ := Finset.mem_filter.mp hi
      exact (has_cup.mp (hp i hi)).resolve_left hNot
    have hsum : InFirst.card + Outside.card = C.card :=
      Finset.card_filter_add_card_filter_not (s := C) (fun v => Has (colourMask m col) v)
    simp only [List.length_cons]
    omega

/-- A no-clique certificate contains the colouring prefix and a child for
every vertex that the colouring does not cover. -/
inductive NoCliqueTree where
  | node (colours : List Colour) (children : List (Nat × NoCliqueTree))

def checkChildren (m : Model) (rec : Nat → NoCliqueTree → Bool) :
    Nat → Nat → List (Nat × NoCliqueTree) → Bool
  | _, pending, [] => pending == 0
  | p, pending, (v, child) :: children =>
    let p' := diff p (single v)
    pending.testBit v && rec (p' &&& m.row v) child &&
      checkChildren m rec p' (diff pending (single v)) children

def checkTree (m : Model) : Nat → Nat → NoCliqueTree → Bool
  | 0, _, _ => false
  | k+1, p, .node cols children =>
    decide (cols.length ≤ k) && cols.all (colourOK m) &&
      checkChildren m (checkTree m k) p (diff p (coloursMask m cols)) children

theorem children_cover (m : Model) (rec : Nat → NoCliqueTree → Bool) (k : Nat)
    (hrec : ∀ p tree C, rec p tree = true → Covers p C → Clique m.row C → C.card < k)
    (p pending : Nat) (children : List (Nat × NoCliqueTree)) (C : Finset Nat)
    (h : checkChildren m rec p pending children = true) (hp : Covers p C)
    (hc : Clique m.row C) (hk : k + 1 ≤ C.card) :
    ∀ v ∈ C, ¬Has pending v := by
  induction children generalizing p pending with
  | nil =>
    have he : pending = 0 := beq_iff_eq.mp h
    simp [he, Has]
  | cons head tail ih =>
    obtain ⟨v, child⟩ := head
    change (pending.testBit v && rec (diff p (single v) &&& m.row v) child &&
      checkChildren m rec (diff p (single v)) (diff pending (single v)) tail) = true at h
    have htail := (Bool.and_eq_true_iff.mp h).2
    have hchild := (Bool.and_eq_true_iff.mp (Bool.and_eq_true_iff.mp h).1).2
    have hv : v ∉ C := by
      intro hx
      have hp' : Covers (diff p (single v) &&& m.row v) (C.erase v) := by
        intro i hi
        obtain ⟨hne, hi⟩ := Finset.mem_erase.mp hi
        exact has_cap.mpr ⟨has_diff.mpr ⟨hp i hi, fun hb => hne (has_single.mp hb)⟩,
          hc v hx i hi (Ne.symm hne)⟩
      have he := hrec _ child _ hchild hp' (clique_mono hc (Finset.erase_subset _ _))
      rw [Finset.card_erase_of_mem hx] at he
      omega
    have hp' : Covers (diff p (single v)) C := by
      intro i hi
      refine has_diff.mpr ⟨hp i hi, fun he => hv ?_⟩
      simpa only [← has_single.mp he] using hi
    intro i hi hb
    exact ih _ _ htail hp' i hi (has_diff.mpr ⟨hb, fun he => hv (by simpa only [← has_single.mp he] using hi)⟩)

theorem checkTree_sound {m : Model} (hm : Valid m) (k p : Nat) (tree : NoCliqueTree)
    (C : Finset Nat) (h : checkTree m k p tree = true) (hp : Covers p C)
    (hc : Clique m.row C) : C.card < k := by
  induction k generalizing p tree C with
  | zero => simp [checkTree] at h
  | succ k ih =>
    cases tree with
    | node cols children =>
      change (decide (cols.length ≤ k) && cols.all (colourOK m) &&
        checkChildren m (checkTree m k) p (diff p (coloursMask m cols)) children) = true at h
      have hchildren := (Bool.and_eq_true_iff.mp h).2
      have hprefix := Bool.and_eq_true_iff.mp (Bool.and_eq_true_iff.mp h).1
      have hlen := hprefix.1
      have hcols := hprefix.2
      by_contra! hlarge
      have hcover := children_cover m (checkTree m k) k ih p
        (diff p (coloursMask m cols)) children C hchildren hp hc hlarge
      have hCol : Covers (coloursMask m cols) C := by
        intro v hv
        by_contra he
        exact hcover v hv (has_diff.mpr ⟨hp v hv, he⟩)
      have hcount := colours_card m hm cols C hcols hCol hc
      have hn : cols.length ≤ k := of_decide_eq_true hlen
      omega

end BinaryDeletion.BD01
