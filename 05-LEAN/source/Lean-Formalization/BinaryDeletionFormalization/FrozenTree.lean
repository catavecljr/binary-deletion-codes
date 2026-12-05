module

public import BinaryDeletionFormalization.CliqueSearch

@[expose] public section

namespace BinaryDeletion.FrozenTree

open CliqueSearch

/-- The first available vertex in the ordered list starts the next colour.
Vertices blocked by this class remain in their original order for later classes. -/
def layer (row : Nat → Nat) : Nat → List Nat → List Nat × List Nat
  | _, [] => ([], [])
  | blocked, v :: vs =>
    if blocked.testBit v then
      let rest := layer row blocked vs
      (rest.1, v :: rest.2)
    else
      let rest := layer row (blocked ||| row v) vs
      (v :: rest.1, rest.2)

def layers (row : Nat → Nat) : Nat → List Nat → Option (List (List Nat))
  | _, [] => some []
  | 0, _ :: _ => none
  | fuel + 1, v :: vs => do
    let part := layer row 0 (v :: vs)
    let rest ← layers row fuel part.2
    return part.1 :: rest

/-- Check the terminal colour cutoff on the pool remaining after the required branches. -/
def cutoff (row : Nat → Nat) : Nat → List Nat → Bool
  | 0, pool => pool.isEmpty
  | k + 1, pool => cutoff row k (layer row 0 pool).2

def visits (row : Nat → Nat) (child : List Nat → Nat → Option Nat)
    (stop : List Nat → Bool) : List Nat → List Nat → Nat → Option Nat
  | [], pool, pos => if stop pool then some pos else none
  | v :: vs, pool, pos => do
    let next ← child (pool.filter (fun w => (row v).testBit w)) pos
    visits row child stop vs (pool.filter (fun w => w != v)) next

/-- Each successful node consumes its tag and every scheduled child. The cursor
points at the first byte belonging to the next sibling. Target zero has no proof. -/
def node (row : Nat → Nat) (bytes : Array UInt8) : Nat → List Nat → Nat → Option Nat
  | 0, _, _ => none
  | k + 1, pool, pos => do
    let tag ← bytes[pos]?
    if pool.length < k + 1 then
      if tag == 0 then some (pos + 1) else none
    else if tag == 1 && k != 0 then
      let cols ← layers row pool.length pool
      let branches := (cols.drop k).flatten.reverse
      visits row (node row bytes k) (cutoff row k) branches pool (pos + 1)
    else none

def rowAt (rows : Array Nat) (v : Nat) : Nat := rows[v]?.getD 0

def replay (rows : Array Nat) (target : Nat) (bytes : Array UInt8) : Option Nat := do
  let consumed ← node (rowAt rows) bytes target (List.range rows.size) 0
  if consumed == bytes.size then some consumed else none

theorem replay_consumes {rows : Array Nat} {k consumed : Nat} {bytes : Array UInt8}
    (h : replay rows k bytes = some consumed) : consumed = bytes.size := by
  unfold replay at h
  cases hn : node (rowAt rows) bytes k (List.range rows.size) 0 with
  | none => simp [hn] at h
  | some final =>
    by_cases he : final = bytes.size
    · have hu : bytes.size = consumed := by simpa [hn, he] using h
      exact hu.symm
    · simp [hn, he] at h

private abbrev Within (C : Finset Nat) (pool : List Nat) : Prop :=
  ∀ v ∈ C, v ∈ pool

private theorem within_card {C : Finset Nat} {pool : List Nat} (h : Within C pool) :
    C.card ≤ pool.length := by
  have hs : C ⊆ pool.toFinset := fun v hv => List.mem_toFinset.mpr (h v hv)
  exact (Finset.card_le_card hs).trans (by apply List.toFinset_card_le)

private theorem layer_covers (row : Nat → Nat) (blocked : Nat) (pool : List Nat) (w : Nat)
    (h : w ∈ pool) : w ∈ (layer row blocked pool).1 ∨ w ∈ (layer row blocked pool).2 := by
  induction pool generalizing blocked with
  | nil => simp at h
  | cons v vs ih =>
    rcases List.mem_cons.mp h with he | ht
    · subst v
      by_cases hb : blocked.testBit w = true <;> simp [layer, hb]
    · by_cases hb : blocked.testBit v = true
      · rcases ih blocked ht with ha | ha <;> simp [layer, hb, ha]
      · rcases ih (blocked ||| row v) ht with ha | ha <;> simp [layer, hb, ha]

private theorem layer_avoids (row : Nat → Nat) (blocked : Nat) (pool : List Nat) (w : Nat)
    (h : w ∈ (layer row blocked pool).1) : ¬Has blocked w := by
  induction pool generalizing blocked with
  | nil => simp [layer] at h
  | cons v vs ih =>
    by_cases hb : blocked.testBit v = true
    · exact ih blocked (by simpa [layer, hb] using h)
    · have hh : w = v ∨ w ∈ (layer row (blocked ||| row v) vs).1 := by
        simpa [layer, hb] using h
      rcases hh with rfl | ht
      · exact hb
      · exact fun hit => ih _ ht (has_cup.mpr (Or.inl hit))

private theorem layer_small (row : Nat → Nat) (blocked : Nat) (pool : List Nat)
    (C : Finset Nat) (hc : Clique row C) (h : Within C (layer row blocked pool).1) :
    C.card ≤ 1 := by
  induction pool generalizing blocked with
  | nil =>
    have he : Within C [] := by simpa [layer] using h
    have hh := within_card he
    simpa using Nat.le_trans hh (by decide : ([] : List Nat).length ≤ 1)
  | cons v vs ih =>
    by_cases hb : blocked.testBit v = true
    · apply ih blocked
      simpa [layer, hb] using h
    · have hs (w : Nat) (hw : w ∈ C) : w = v ∨ w ∈ (layer row (blocked ||| row v) vs).1 := by
        simpa [layer, hb] using h w hw
      by_cases hv : v ∈ C
      · have only (w : Nat) (hw : w ∈ C) : w = v := by
          rcases hs w hw with e | other
          · exact e
          · by_contra ne
            exact layer_avoids row (blocked ||| row v) vs w other
              (has_cup.mpr (Or.inr (hc v hv w hw (Ne.symm ne))))
        exact Finset.card_le_one.mpr (fun a ha b hb' => (only a ha).trans (only b hb').symm)
      · apply ih (blocked ||| row v)
        intro w hw
        exact (hs w hw).resolve_left (fun e => hv (e ▸ hw))

private theorem cutoff_sound (row : Nat → Nat) (k : Nat) (pool : List Nat) (C : Finset Nat)
    (h : cutoff row k pool = true) (hp : Within C pool) (hc : Clique row C) : C.card ≤ k := by
  induction k generalizing pool C with
  | zero =>
    have he : pool = [] := List.nil_of_isEmpty h
    simpa [he] using within_card hp
  | succ k ih =>
    let part := layer row 0 pool
    let left := C.filter (fun v => v ∈ part.1)
    let right := C.filter (fun v => v ∉ part.1)
    have hl : left.card ≤ 1 := layer_small row 0 pool left (clique_mono hc (Finset.filter_subset _ _))
      (fun _ hv => (Finset.mem_filter.mp hv).2)
    have hr : right.card ≤ k := by
      apply ih part.2 right h _ (clique_mono hc (Finset.filter_subset _ _))
      intro v hv
      obtain ⟨hm, hn⟩ := Finset.mem_filter.mp hv
      exact (layer_covers row 0 pool v (hp v hm)).resolve_left hn
    have hsum : left.card + right.card = C.card :=
      Finset.card_filter_add_card_filter_not (s := C) (fun v => v ∈ part.1)
    omega

private theorem visits_sound (row : Nat → Nat) (visit : List Nat → Nat → Option Nat)
    (stop : List Nat → Bool) (k : Nat)
    (child_ok : ∀ p i j C, visit p i = some j → Within C p → Clique row C → C.card < k)
    (stop_ok : ∀ p C, stop p = true → Within C p → Clique row C → C.card ≤ k)
    (vs pool : List Nat) (i j : Nat) (C : Finset Nat)
    (h : visits row visit stop vs pool i = some j) (hp : Within C pool) (hc : Clique row C) :
    C.card < k + 1 := by
  induction vs generalizing pool i with
  | nil =>
    by_cases hs : stop pool = true
    · exact Nat.lt_succ_of_le (stop_ok _ _ hs hp hc)
    · simp [visits, hs] at h
  | cons v vs ih =>
    let neighbours := pool.filter (fun w => (row v).testBit w)
    cases hn : visit neighbours i with
    | none =>
      dsimp only [neighbours] at hn
      simp [visits, hn] at h
    | some next =>
      dsimp only [neighbours] at hn
      have ht : visits row visit stop vs (pool.filter (fun w => w != v)) next = some j := by
        simpa [visits, hn] using h
      by_cases hv : v ∈ C
      · have smaller : Within (C.erase v) neighbours := by
          intro w hw
          obtain ⟨hne, hm⟩ := Finset.mem_erase.mp hw
          exact List.mem_filter.mpr ⟨hp w hm, hc v hv w hm (Ne.symm hne)⟩
        have hs := child_ok _ _ _ _ hn smaller (clique_mono hc (Finset.erase_subset _ _))
        rw [Finset.card_erase_of_mem hv] at hs
        omega
      · apply ih _ next ht
        intro w hw
        exact List.mem_filter.mpr ⟨hp w hw, bne_iff_ne.mpr (fun e => hv (e ▸ hw))⟩

private theorem node_sound (row : Nat → Nat) (bytes : Array UInt8) (k : Nat)
    (p : List Nat) (i j : Nat) (C : Finset Nat)
    (h : node row bytes k p i = some j) (hp : Within C p) (hc : Clique row C) :
    C.card < k := by
  induction k generalizing p i j C with
  | zero => simp [node] at h
  | succ k ih =>
    cases htag : bytes[i]? with
    | none => simp [node, htag] at h
    | some tag =>
      by_cases hlen : p.length < k + 1
      · exact Nat.lt_of_le_of_lt (within_card hp) hlen
      · cases hs : layers row p.length p with
        | none => simp [node, htag, hlen, hs] at h
        | some cols =>
          simp [node, htag, hlen, hs] at h
          exact visits_sound row (node row bytes k) (cutoff row k) k ih
            (fun pool D => cutoff_sound row k pool D)
            (cols.drop k).flatten.reverse p (i+1) j C h.2 hp hc

/-- Soundness uses the accepted subtree at every required vertex and the
independent classes that cover the remaining pool at the colour cutoff. -/
theorem replay_sound {rows : Array Nat} {k consumed : Nat} {bytes : Array UInt8}
    (h : replay rows k bytes = some consumed) (C : Finset Nat)
    (hp : ∀ v ∈ C, v < rows.size) (hc : Clique (rowAt rows) C) : C.card < k := by
  cases hn : node (rowAt rows) bytes k (List.range rows.size) 0 with
  | none => simp [replay, hn] at h
  | some j => exact node_sound _ _ _ _ _ _ C hn (fun v hv => List.mem_range.mpr (hp v hv)) hc

/-- Indexable rows permit the concrete graph to share immutable chunks across reductions. -/
def replayIndexed (row : Nat → Nat) (size k : Nat) (bytes : Array UInt8) : Option Nat := do
  let endPos ← node row bytes k (List.range size) 0
  if endPos == bytes.size then some endPos else none

theorem replayIndexed_array (rows : Array Nat) (k : Nat) (bytes : Array UInt8) :
    replayIndexed (rowAt rows) rows.size k bytes = replay rows k bytes := rfl

theorem replayIndexed_sound {row : Nat → Nat} {size k consumed : Nat} {bytes : Array UInt8}
    (h : replayIndexed row size k bytes = some consumed) (C : Finset Nat)
    (hp : ∀ v ∈ C, v < size) (hc : Clique row C) : C.card < k := by
  cases hn : node row bytes k (List.range size) 0 with
  | none => simp [replayIndexed, hn] at h
  | some j => exact node_sound _ _ _ _ _ _ C hn (fun v hv => List.mem_range.mpr (hp v hv)) hc

end BinaryDeletion.FrozenTree
