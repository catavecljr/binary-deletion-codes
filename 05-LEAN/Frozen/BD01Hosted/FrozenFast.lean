import BinaryDeletionFormalization.FrozenTree

namespace BinaryDeletion.FrozenFast
open CliqueSearch

/-- Locate the first set bit in the low 2^depth bits. Restart in the high half
only when the low half contains no set bit. -/
def firstWithin : Nat → Nat → Nat
  | 0, _ => 0
  | d+1, p =>
    let half := 2 ^ d
    let low := p % 2 ^ half
    if low = 0 then half + firstWithin d (p >>> half)
    else firstWithin d low

private theorem firstWithin_spec (d p : Nat)
    (hp : p ≠ 0) (hb : p < 2 ^ (2 ^ d)) :
    Has p (firstWithin d p) ∧ ∀ i < firstWithin d p, p.testBit i = false := by
  induction d generalizing p with
  | zero =>
    have h : p = 1 := by
      change p < 2 at hb
      omega
    subst p
    constructor
    · decide
    · intro i hi
      simp [firstWithin] at hi
  | succ d ih =>
    let half := 2 ^ d
    let low := p % 2 ^ half
    have htotal : 2 ^ (2 ^ (d+1)) = (2 ^ half) * (2 ^ half) := by
      rw [Nat.pow_succ, Nat.mul_two, Nat.pow_add]
    have hh : (p >>> half) < 2 ^ half := by
      rw [Nat.shiftRight_eq_div_pow, Nat.div_lt_iff_lt_mul (Nat.two_pow_pos _)]
      simpa only [htotal] using hb
    have hlo : low < 2 ^ half := Nat.mod_lt _ (Nat.two_pow_pos _)
    by_cases h : low = 0
    · have hhigh : p >>> half ≠ 0 := by
        intro hz
        have eq := Nat.mod_add_div p (2 ^ half)
        change low + 2 ^ half * (p / 2 ^ half) = p at eq
        rw [← Nat.shiftRight_eq_div_pow, h, hz] at eq
        exact hp (by omega)
      obtain ⟨hit, minimal⟩ := ih (p >>> half) hhigh hh
      have eq : firstWithin (d+1) p = half + firstWithin d (p >>> half) := by
        rw [firstWithin]
        change (if low = 0 then half + firstWithin d (p >>> half) else firstWithin d low) = _
        rw [ite_eq_left h]
      rw [eq]
      constructor
      · exact (Nat.testBit_shiftRight p).symm.trans hit
      · intro i hi
        by_cases ilow : i < half
        · have same : low.testBit i = p.testBit i := by
            simp [low, Nat.testBit_mod_two_pow, ilow]
          rw [h] at same
          simpa using same.symm
        · obtain ⟨j, rfl⟩ : ∃ j, i = half + j := ⟨i-half, by omega⟩
          exact (Nat.testBit_shiftRight p).symm.trans (minimal j (by omega))
    · obtain ⟨hit, minimal⟩ := ih low h hlo
      have bitlt : firstWithin d low < half := by
        by_contra hn
        have hn' : half ≤ firstWithin d low := by omega
        have same : low.testBit (firstWithin d low) = false := by
          have e : low % 2 ^ half = low := Nat.mod_eq_of_lt hlo
          calc
            low.testBit (firstWithin d low) = (low % 2 ^ half).testBit (firstWithin d low) :=
              congrArg (fun x => x.testBit (firstWithin d low)) e.symm
            _ = false := by simp [Nat.testBit_mod_two_pow, hn]
        exact Bool.noConfusion (hit.symm.trans same)
      have eq : firstWithin (d+1) p = firstWithin d low := by
        rw [firstWithin]
        change (if low = 0 then half + firstWithin d (p >>> half) else firstWithin d low) = _
        rw [ite_eq_right h]
      rw [eq]
      have same (i : Nat) (hi : i < half) : low.testBit i = p.testBit i := by
        simp [low, Nat.testBit_mod_two_pow, hi]
      exact ⟨(same _ bitlt).symm.trans hit, fun i hi =>
        (same i (by omega)).symm.trans (minimal i hi)⟩

def pick (depth p : Nat) : Nat :=
  if p < 2 ^ (2 ^ depth) then firstWithin depth p else p.log2

theorem pick_first {d p : Nat} (hp : p ≠ 0) (hb : p < 2 ^ (2 ^ d)) :
    Has p (pick d p) ∧ ∀ i < pick d p, p.testBit i = false := by
  simpa [pick, hb] using firstWithin_spec d p hp hb

theorem pick_mem {d p : Nat} (hp : p ≠ 0) : Has p (pick d p) := by
  by_cases hb : p < 2 ^ (2 ^ d)
  · exact (pick_first hp hb).1
  · simpa [pick, hb] using has_log2 hp

/-- Check the cardinality cutoff using at most k bit removals. -/
def small (d : Nat) : Nat → Nat → Bool
  | 0, _ => false
  | k+1, p => if p = 0 then true else small d k (diff p (single (pick d p)))

theorem small_sound {d k p : Nat} {C : Finset Nat}
    (h : small d k p = true) (hc : Covers p C) : C.card < k := by
  induction k generalizing p C with
  | zero => simp [small] at h
  | succ k ih =>
    by_cases hp : p = 0
    · have e : C = ∅ := Finset.eq_empty_iff_forall_notMem.mpr
        (fun i hi => by have q := hc i hi; simp [hp, Has] at q)
      simp [e]
    · let v := pick d p
      have next : small d k (diff p (single v)) = true := by simpa [small, hp, v] using h
      have cov : Covers (diff p (single v)) (C.erase v) := by
        intro i hi
        obtain ⟨ne, hm⟩ := Finset.mem_erase.mp hi
        exact has_diff.mpr ⟨hc i hm, fun e => ne (has_single.mp e)⟩
      have hlt := ih next cov
      by_cases hv : v ∈ C
      · rw [Finset.card_erase_of_mem hv] at hlt
        omega
      · rw [Finset.erase_eq_of_notMem hv] at hlt
        omega

/-- Select the same greedy colour in rank order, represented by a mask and its
ascending vertex list. -/
def layer (row : Nat → Nat) (d : Nat) : Nat → Nat → Nat × List Nat
  | 0, _ => (0, [])
  | fuel + 1, p =>
    if p = 0 then (0, [])
    else
      let v := pick d p
      let rest := layer row d fuel (diff p (single v ||| row v))
      (single v ||| rest.1, v :: rest.2)

private theorem layer_subset (row : Nat → Nat) (d fuel p i : Nat) :
    Has (layer row d fuel p).1 i → Has p i := by
  induction fuel generalizing p with
  | zero => simp [layer, Has]
  | succ f ih =>
    rw [layer]
    split
    · simp [Has]
    · intro h
      rcases has_cup.mp h with he | hr
      · rw [has_single.mp he]
        exact pick_mem ‹p ≠ 0›
      · exact (has_diff.mp (ih _ hr)).1

private theorem layer_card (row : Nat → Nat) (d fuel p : Nat) (C : Finset Nat)
    (hh : Covers (layer row d fuel p).1 C) (hc : Clique row C) : C.card ≤ 1 := by
  induction fuel generalizing p C with
  | zero =>
    apply Finset.card_le_one.mpr
    intro i hi
    exact False.elim (by simpa [layer, Has] using hh i hi)
  | succ f ih =>
    rw [layer] at hh
    split at hh
    · apply Finset.card_le_one.mpr
      intro i hi
      exact False.elim (by simpa [Has] using hh i hi)
    · let v := pick d p
      by_cases hv : v ∈ C
      · apply Finset.card_le_one.mpr
        intro i hi j hj
        have only (a : Nat) (ha : a ∈ C) : a = v := by
          rcases has_cup.mp (hh a ha) with h | h
          · exact has_single.mp h
          · obtain ⟨_, hb⟩ := has_diff.mp (layer_subset row d f _ a h)
            have hne : v ≠ a := fun e => hb (has_cup.mpr (Or.inl (has_single.mpr e.symm)))
            exact False.elim (hb (has_cup.mpr (Or.inr (hc v hv a ha hne))))
        exact (only i hi).trans (only j hj).symm
      · apply ih (diff p (single v ||| row v)) _ ?_ hc
        intro i hi
        rcases has_cup.mp (hh i hi) with h | h
        · exact False.elim (hv (Eq.mp (congrArg (fun x => x ∈ C) (show i = v from has_single.mp h)) hi))
        · exact h

def uncovered (row : Nat → Nat) (d size : Nat) : Nat → Nat → Nat
  | 0, p => p
  | k+1, p => if p = 0 then 0 else uncovered row d size k (diff p (layer row d size p).1)

theorem colour_bound (row : Nat → Nat) (d size k p : Nat) (C : Finset Nat)
    (hp : Covers p C) (hc : Clique row C)
    (havoid : ∀ i ∈ C, ¬Has (uncovered row d size k p) i) : C.card ≤ k := by
  induction k generalizing p C with
  | zero =>
    have hEmpty : C = ∅ := Finset.eq_empty_iff_forall_notMem.mpr
      (fun i hi => havoid i hi (hp i hi))
    simp [hEmpty]
  | succ k ih =>
    by_cases hz : p = 0
    · have hEmpty : C = ∅ := Finset.eq_empty_iff_forall_notMem.mpr
        (fun i hi => by have q := hp i hi; simp [Has, hz] at q)
      simp [hEmpty]
    · let c := (layer row d size p).1
      let left := C.filter (fun v => Has c v)
      let right := C.filter (fun v => ¬Has c v)
      have hl : left.card ≤ 1 := layer_card row d size p left
        (fun i hi => (Finset.mem_filter.mp hi).2) (clique_mono hc (Finset.filter_subset _ _))
      have hr : right.card ≤ k := by
        apply ih (diff p c) right
        · intro i hi
          obtain ⟨hm, hn⟩ := Finset.mem_filter.mp hi
          exact has_diff.mpr ⟨hp i hm, hn⟩
        · exact clique_mono hc (Finset.filter_subset _ _)
        · intro i hi
          have hn := havoid i (Finset.mem_filter.mp hi).1
          simpa [uncovered, hz, c] using hn
      have hsum : left.card + right.card = C.card :=
        Finset.card_filter_add_card_filter_not (s := C) (fun v => Has c v)
      omega

/-- Enumerate only the classes beyond the cutoff, in reverse greedy order. -/
def schedule (row : Nat → Nat) (d size : Nat) :
    Nat → Nat → List Nat → Option (List Nat)
  | 0, p, acc => if p = 0 then some acc else none
  | fuel + 1, p, acc =>
    if p = 0 then some acc else
      let c := layer row d size p
      schedule row d size fuel (diff p c.1) (c.2.reverse ++ acc)

def visits (row : Nat → Nat) (child : Nat → Nat → Option Nat) (todo : Nat) :
    List Nat → Nat → Nat → Option Nat
  | [], p, pos => if p &&& todo = 0 then some pos else none
  | v :: vs, p, pos => do
    let next ← child (p &&& row v) pos
    visits row child todo vs (diff p (single v)) next

def node (row : Nat → Nat) (d size : Nat) (tagAt : Nat → Option UInt8) :
    Nat → Nat → Nat → Option Nat
  | 0, _, _ => none
  | k+1, p, pos => do
    let tag ← tagAt pos
    if small d (k+1) p then
      if tag == 0 then some (pos+1) else none
    else if tag == 1 && k != 0 then
      let todo := uncovered row d size k p
      let vs ← schedule row d size size todo []
      visits row (node row d size tagAt k) todo vs p (pos+1)
    else none

def replay (row : Nat → Nat) (d size len : Nat) (tagAt : Nat → Option UInt8) (k : Nat) :
    Option Nat := do
  let pos ← node row d size tagAt k (2 ^ size - 1) 0
  if pos == len then some pos else none

private theorem visits_sound (row : Nat → Nat) (child : Nat → Nat → Option Nat)
    (todo k : Nat)
    (child_ok : ∀ p i j C, child p i = some j → Covers p C → Clique row C → C.card < k)
    (initial : Nat)
    (stop_ok : ∀ C, Covers initial C → Clique row C → (∀ i ∈ C, ¬Has todo i) → C.card ≤ k)
    (vs : List Nat) (p i j : Nat) (C : Finset Nat)
    (h : visits row child todo vs p i = some j) (hp : Covers p C) (hc : Clique row C)
    (hinit : Covers initial C) :
    C.card < k + 1 := by
  induction vs generalizing p i with
  | nil =>
    by_cases he : p &&& todo = 0
    · apply Nat.lt_succ_of_le (stop_ok C hinit hc ?_)
      intro v hv got
      have bit := has_cap.mpr ⟨hp v hv, got⟩
      simp [he, Has] at bit
    · simp [visits, he] at h
  | cons v vs ih =>
    cases hn : child (p &&& row v) i with
    | none => simp [visits, hn] at h
    | some next =>
      have ht : visits row child todo vs (diff p (single v)) next = some j := by
        simpa [visits, hn] using h
      by_cases hv : v ∈ C
      · have smaller : Covers (p &&& row v) (C.erase v) := by
          intro w hw
          obtain ⟨ne, hm⟩ := Finset.mem_erase.mp hw
          exact has_cap.mpr ⟨hp w hm, hc v hv w hm ne.symm⟩
        have hs := child_ok _ _ _ _ hn smaller (clique_mono hc (Finset.erase_subset _ _))
        rw [Finset.card_erase_of_mem hv] at hs
        omega
      · exact ih _ _ ht (fun w hw => has_diff.mpr
          ⟨hp w hw, fun he => hv (has_single.mp he ▸ hw)⟩)

theorem node_sound (row : Nat → Nat) (d size : Nat) (tagAt : Nat → Option UInt8)
    (k p i j : Nat) (C : Finset Nat)
    (h : node row d size tagAt k p i = some j) (hp : Covers p C) (hc : Clique row C) :
    C.card < k := by
  induction k generalizing p i j C with
  | zero => simp [node] at h
  | succ k ih =>
    cases he : tagAt i with
    | none => simp [node, he] at h
    | some tag =>
      by_cases hs : small d (k+1) p = true
      · exact small_sound hs hp
      · let todo := uncovered row d size k p
        by_cases htag : tag = 1 ∧ k ≠ 0
        · cases hv : schedule row d size size todo [] with
          | none =>
            simp [node, he, hs, htag, show schedule row d size size
              (uncovered row d size k p) [] = none from hv] at h
          | some vs =>
            have ht : visits row (node row d size tagAt k) todo vs p (i+1) = some j := by
              simpa [node, he, hs, htag, show schedule row d size size
                (uncovered row d size k p) [] = some vs from hv] using h
            exact visits_sound row (node row d size tagAt k) todo k ih p
              (colour_bound row d size k p) vs p (i+1) j C ht hp hc hp
        · simp [node, he, hs, htag] at h

theorem replay_sound {row : Nat → Nat} {d size len k used : Nat}
    {tagAt : Nat → Option UInt8}
    (h : replay row d size len tagAt k = some used) (C : Finset Nat)
    (hp : ∀ i ∈ C, i < size) (hc : Clique row C) : C.card < k := by
  cases hn : node row d size tagAt k (2 ^ size - 1) 0 with
  | none => simp [replay, hn] at h
  | some j =>
    apply node_sound row d size tagAt k _ 0 j C hn _ hc
    intro i hi
    simp [Has, hp i hi]

theorem replay_consumes {row : Nat → Nat} {d size len k used : Nat}
    {tagAt : Nat → Option UInt8} (h : replay row d size len tagAt k = some used) :
    used = len := by
  cases hn : node row d size tagAt k (2 ^ size - 1) 0 with
  | none => simp [replay, hn] at h
  | some j =>
    by_cases ht : j = len
    · have e : len = used := by simpa [replay, hn, ht] using h
      exact e.symm
    · simp [replay, hn, ht] at h

def replayFile (row : Nat → Nat) (d size : Nat) (bytes : Array UInt8) (k : Nat) :
    Option Nat :=
  replay row d size bytes.size (fun i => bytes[i]?) k

/-- A segment visits its required children and returns the ordered search state
at the entry to the next segment. -/
def walk (row : Nat → Nat) (child : Nat → Nat → Option Nat) :
    List Nat → Nat → Nat → Option (Nat × Nat)
  | [], p, pos => some (p, pos)
  | v :: vs, p, pos => do
    let next ← child (p &&& row v) pos
    walk row child vs (diff p (single v)) next

theorem walk_step {row : Nat → Nat} {child : Nat → Nat → Option Nat}
    {v p pos next childPool remaining finalPool finish : Nat} {vs : List Nat}
    (filter_eq : p &&& row v = childPool)
    (remove_eq : diff p (single v) = remaining)
    (subtree : child childPool pos = some next)
    (tail : walk row child vs remaining next = some (finalPool, finish)) :
    walk row child (v :: vs) p pos = some (finalPool, finish) := by
  simp [walk, filter_eq, remove_eq, subtree, tail]

theorem walk_join {row : Nat → Nat} {child : Nat → Nat → Option Nat}
    {p pos midPool middle finalPool finish : Nat} {a b : List Nat}
    (ha : walk row child a p pos = some (midPool, middle))
    (hb : walk row child b midPool middle = some (finalPool, finish)) :
    walk row child (a ++ b) p pos = some (finalPool, finish) := by
  induction a generalizing p pos with
  | nil =>
    simp [walk] at ha
    simpa [ha.1, ha.2] using hb
  | cons v vs ih =>
    cases eq : child (p &&& row v) pos with
    | none => simp [walk, eq] at ha
    | some j =>
      simp [walk, eq] at ha ⊢
      exact ih ha

theorem visits_of_walk {row : Nat → Nat} {child : Nat → Nat → Option Nat}
    {p pos todo finalPool finish : Nat} {vs : List Nat}
    (hw : walk row child vs p pos = some (finalPool, finish))
    (stop : finalPool &&& todo = 0) :
    visits row child todo vs p pos = some finish := by
  induction vs generalizing p pos with
  | nil =>
    simp [walk] at hw
    simp [visits, hw.1, hw.2, stop]
  | cons v vs ih =>
    cases eq : child (p &&& row v) pos with
    | none => simp [walk, eq] at hw
    | some j =>
      simp [walk, visits, eq] at hw ⊢
      exact ih hw

theorem branch_of_walk {row : Nat → Nat} {d size k p i j todo finalPool : Nat}
    {tagAt : Nat → Option UInt8} {vs : List Nat}
    (tag : tagAt i = some 1) (hk : k ≠ 0) (large : small d (k+1) p = false)
    (remain : uncovered row d size k p = todo)
    (order : schedule row d size size todo [] = some vs)
    (walked : walk row (node row d size tagAt k) vs p (i+1) = some (finalPool, j))
    (stop : finalPool &&& todo = 0) :
    node row d size tagAt (k+1) p i = some j := by
  simp [node, tag, hk, large, remain, order, visits_of_walk walked stop]

end BinaryDeletion.FrozenFast
