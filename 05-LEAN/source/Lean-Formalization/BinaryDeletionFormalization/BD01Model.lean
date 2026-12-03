module


public import BinaryDeletionFormalization.BitMasks

@[expose] public section

namespace BinaryDeletion.BD01

open CliqueSearch

/-- The finite certificate lists words, their inverse rank, ball masks,
output-owner masks and compatibility rows, all in one vertex order. -/
structure Model where
  size : Nat
  word : Nat → Nat
  rank : Nat → Nat
  ball : Nat → Nat
  owner : Nat → Nat
  row : Nat → Nat

def rawBall (w : Nat) : Nat := wordBallMask 12 3 (wordFromNat 12 w)

def expectedOwners (m : Model) (output : Nat) : Nat :=
  pack (fun i => (m.ball i).testBit output) m.size

def blockers (m : Model) (b : Nat) : Nat → Nat
  | 0 => 0
  | j + 1 => blockers m b j ||| (if b.testBit j then m.owner j else 0)

def allVertices (m : Model) : Nat := 2 ^ m.size - 1

theorem has_allVertices (m : Model) (i : Nat) :
    Has (allVertices m) i ↔ i < m.size := by
  simp [allVertices, Has]

def expectedRow (m : Model) (i : Nat) : Nat :=
  diff (allVertices m) (blockers m (m.ball i) 512)

def wordsOK (m : Model) (i : Nat) : Bool :=
  m.ball i == rawBall (m.word i)

def routeOK (m : Model) (i : Nat) : Bool :=
  let b := rawBall i
  if b.testBit 0 || b.testBit 511 then true
  else decide (m.rank i < m.size) && m.word (m.rank i) == i

def ownersOK (m : Model) (j : Nat) : Bool :=
  m.owner j == expectedOwners m j

def edgesOK (m : Model) (i : Nat) : Bool :=
  m.row i == expectedRow m i

structure Valid (m : Model) : Prop where
  words : ∀ i < m.size, wordsOK m i = true
  routes : ∀ i < 4096, routeOK m i = true
  owners : ∀ j < 512, ownersOK m j = true
  edges : ∀ i < m.size, edgesOK m i = true

theorem blocker_witness (m : Model) (b u k : Nat)
    (h : Has (blockers m b k) u) :
    ∃ j < k, Has b j ∧ Has (m.owner j) u := by
  induction k with
  | zero => simp [blockers, Has] at h
  | succ k ih =>
    rcases has_cup.mp h with h | h
    · obtain ⟨i, hi, hh⟩ := ih h
      exact ⟨i, by omega, hh⟩
    · by_cases hb : Has b k
      · exact ⟨k, by omega, hb, by simpa [hb] using h⟩
      · simp [Has, Bool.eq_false_iff.mpr hb] at h

theorem row_complete {m : Model} (hm : Valid m) {i j : Nat}
    (hi : i < m.size) (hj : j < m.size) (hdisj : m.ball i &&& m.ball j = 0) :
    Has (m.row i) j := by
  have he : m.row i = expectedRow m i := beq_iff_eq.mp (hm.edges i hi)
  rw [he, expectedRow]
  apply has_diff.mpr
  refine ⟨(has_allVertices _ _).mpr hj, ?_⟩
  intro hc
  obtain ⟨o, ho, hb, hown⟩ := blocker_witness _ _ _ _ hc
  have howner : m.owner o = expectedOwners m o := beq_iff_eq.mp (hm.owners o ho)
  have hown' : Has (expectedOwners m o) j := by rw [← howner]; exact hown
  have hBall : Has (m.ball j) o := ((has_pack (fun idx => (m.ball idx).testBit o) m.size j).mp hown').2
  have hh := has_cap.mpr ⟨hb, hBall⟩
  rw [hdisj] at hh
  simp [Has] at hh

theorem route_ball {m : Model} (hm : Valid m) {B : Finset (List Bool)}
    (hB : B ∈ admissibleBalls 12 3) :
    ∃ i < m.size, B = deletionBall 12 3 (wordFromNat 12 (m.word i)) := by
  obtain ⟨hx, hzero, hone⟩ := Finset.mem_filter.mp hB
  obtain ⟨w, _, rfl⟩ := Finset.mem_image.mp hx
  let wr := binIndex (List.ofFn w)
  have hwr : wr < 4096 := by
    have hh := binIndex_lt (List.ofFn w)
    simpa [wr] using hh
  have hwd : wordFromNat 12 wr = w := wordFromNat_binIndex w
  have hExt (i : Nat) (y : List Bool) (hlen : y.length = 9)
      (hyIndex : binIndex y = i) (hy : y ∉ deletionBall 12 3 w) : ¬Has (rawBall wr) i := by
    intro hh
    rw [rawBall, hwd] at hh
    obtain ⟨z, hz, hidx⟩ := (ballMask_spec (List.ofFn w) 9 i).mp hh
    have hlenz := (mem_subsequencesOfLength_iff.mp hz).1
    have hzy := binIndex_injective_same_length (hlenz.trans hlen.symm) (hidx.trans hyIndex.symm)
    exact hy (hzy ▸ hz)
  have hz : (rawBall wr).testBit 0 = false :=
    Bool.eq_false_iff.mpr (hExt 0 (zeroOutput 12 3) (by decide) (by decide) hzero)
  have ho : (rawBall wr).testBit 511 = false :=
    Bool.eq_false_iff.mpr (hExt 511 (oneOutput 12 3) (by decide) (by decide) hone)
  have hr := hm.routes wr hwr
  simp [routeOK, hz, ho] at hr
  exact ⟨m.rank wr, hr.1, by rw [hr.2, hwd]⟩

theorem noBallClique_of_search {m : Model} (hm : Valid m)
    (hcheck : ∀ C : Finset Nat, Covers (allVertices m) C → Clique m.row C → C.card < 11) :
    NoBallClique 12 3 11 := by
  classical
  intro S hS
  have hroute (b : {b // b ∈ S}) :
      ∃ i < m.size, b.val = deletionBall 12 3 (wordFromNat 12 (m.word i)) :=
    route_ball hm (hS.1 b.property)
  choose f hfsize hfball using hroute
  have hfInj : Function.Injective f := by
    intro a b heq
    apply Subtype.ext
    rw [hfball a, hfball b, heq]
  let C := S.attach.image f
  have hcard : C.card = S.card := by
    rw [Finset.card_image_of_injective _ hfInj, Finset.card_attach]
  rw [← hcard]
  apply hcheck C
  · intro i hi
    obtain ⟨a, _, rfl⟩ := Finset.mem_image.mp hi
    exact (has_allVertices _ _).mpr (hfsize a)
  · intro i hi j hj hne
    obtain ⟨a, _, rfl⟩ := Finset.mem_image.mp hi
    obtain ⟨b, _, rfl⟩ := Finset.mem_image.mp hj
    apply row_complete hm (hfsize a) (hfsize b)
    have hal : m.ball (f a) = rawBall (m.word (f a)) := beq_iff_eq.mp (hm.words (f a) (hfsize a))
    have hbl : m.ball (f b) = rawBall (m.word (f b)) := beq_iff_eq.mp (hm.words (f b) (hfsize b))
    rw [hal, hbl]
    have hne' : a.val ≠ b.val := fun h => hne (congrArg f (Subtype.ext h))
    apply disjoint_wordBallMask
    rw [← hfball a, ← hfball b]
    exact hS.2 a.property b.property hne'

/-- Boolean checks on a finite interval, with a theorem for arbitrary indices. -/
def scan (p : Nat → Bool) : Nat → Nat → Bool
  | 0, _ => true
  | count + 1, start => p start && scan p count (start + 1)

theorem scan_at {p : Nat → Bool} {count start i : Nat}
    (h : scan p count start = true) (hi : start ≤ i) (hj : i < start + count) : p i = true := by
  induction count generalizing start with
  | zero => omega
  | succ count ih =>
    obtain ⟨hstart, htail⟩ := Bool.and_eq_true_iff.mp h
    by_cases he : i = start
    · exact he ▸ hstart
    · apply ih htail <;> omega

end BinaryDeletion.BD01
