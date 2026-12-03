module

public import BinaryDeletionFormalization.PackedBallTable
public import BinaryDeletionFormalization.BallDP

@[expose] public section

namespace BinaryDeletion.Residual

open CliqueSearch

structure Model where
  depth : Nat
  size : Nat
  balls : PackedBallTable depth
  rank : Nat → Nat
  owner : Nat → Nat

def ball (m : Model) (i : Nat) : Nat := m.balls.get i

def wordMask (n t w : Nat) : Nat :=
  BD01.rowAt (BD01.ballRow (List.ofFn (wordFromNat n w))) (n - t)

theorem wordMask_correct (n t w : Nat) :
    wordMask n t w = wordBallMask n t (wordFromNat n w) := BD01.ballRow_spec _ _

/-- A retained mask may be a nonempty subset of the deletion ball of a word. -/
def routeOK (m : Model) (n t w : Nat) : Bool :=
  let b := wordMask n t w
  let i := m.rank w
  let reduced := ball m i
  (b.testBit 0 || b.testBit (2 ^ (n - t) - 1)) ||
    (decide (i < m.size) && decide (reduced ≠ 0) && ((reduced &&& b) == reduced))

def ownerOK (m : Model) (o : Nat) : Bool := m.owner o == m.balls.owners o

structure Valid (n t : Nat) (m : Model) : Prop where
  routes : ∀ w < 2 ^ n, routeOK m n t w = true
  owners : ∀ o < 2 ^ (n - t), ownerOK m o = true

theorem owner_sound {n t : Nat} {m : Model} (hm : Valid n t m) {o i : Nat}
    (ho : o < 2 ^ (n - t)) (hi : Has (m.owner o) i) : Has (ball m i) o := by
  have he : m.owner o = m.balls.owners o := beq_iff_eq.mp (hm.owners o ho)
  exact ((PackedBallTable.has_owners m.balls o i).mp (he ▸ hi)).2

def Packing (m : Model) (C : Finset Nat) : Prop :=
  ∀ a ∈ C, ∀ b ∈ C, a ≠ b → ball m a &&& ball m b = 0

theorem packing_mono {m : Model} {C D : Finset Nat} (h : Packing m C) (hs : D ⊆ C) : Packing m D :=
  fun a ha b hb hn => h a (hs ha) b (hs hb) hn

def blockers (owner : Nat → Nat) : Nat → Nat → Nat → Nat
  | 0, offset, b => if b.testBit 0 then owner offset else 0
  | depth + 1, offset, b =>
      if b = 0 then 0 else
        blockers owner depth offset (b &&& below (2 ^ depth)) |||
          blockers owner depth (offset + 2 ^ depth) (b >>> 2 ^ depth)

theorem blocker_sound (owner : Nat → Nat) (depth offset b i : Nat)
    (h : Has (blockers owner depth offset b) i) :
    ∃ j < 2 ^ depth, Has b j ∧ Has (owner (offset + j)) i := by
  induction depth generalizing offset b with
  | zero =>
    by_cases hb : Has b 0
    · exact ⟨0, by decide, hb, by simpa [blockers, hb] using h⟩
    · simp [blockers, Bool.eq_false_iff.mpr hb, Has] at h
  | succ depth ih =>
    by_cases hb : b = 0
    · simp [blockers, hb, Has] at h
    have hor : Has (blockers owner depth offset (b &&& below (2 ^ depth)) |||
        blockers owner depth (offset + 2 ^ depth) (b >>> 2 ^ depth)) i := by
      simpa only [blockers, ite_eq_right hb] using h
    rcases has_cup.mp hor with hl | hr
    · obtain ⟨j, hj, hjb, hjo⟩ := ih offset _ hl
      refine ⟨j, ?_, (has_cap.mp hjb).1, hjo⟩
      rw [Nat.pow_succ, Nat.mul_two]
      omega
    · obtain ⟨j, hj, hjb, hjo⟩ := ih (offset + 2 ^ depth) _ hr
      refine ⟨2 ^ depth + j, ?_, ?_, by simpa only [Nat.add_assoc] using hjo⟩
      · rw [Nat.pow_succ, Nat.mul_two]
        omega
      · simpa [Has, Nat.testBit_shiftRight, Nat.add_comm] using hjb

def active (m : Model) : Nat := below m.size

def neighbours (m : Model) (retained v : Nat) : Nat :=
  diff (active m) (blockers m.owner retained 0 (ball m v))

theorem neighbour_of_disjoint {n t : Nat} {m : Model} (hm : Valid n t m) {a b : Nat}
    (hb : Has (active m) b) (hd : ball m a &&& ball m b = 0) :
    Has (neighbours m (n - t) a) b := by
  apply has_diff.mpr
  refine ⟨hb, ?_⟩
  intro h
  obtain ⟨j, hj, ha, hbo⟩ := blocker_sound _ _ _ _ _ h
  have hbit := has_cap.mpr ⟨ha, owner_sound hm hj (by simpa using hbo)⟩
  simp [hd, Has] at hbit

private theorem deletionMask_avoids {n t : Nat} {w : Word n} {xs : List Bool}
    (hlen : xs.length = n - t) (hxs : xs ∉ deletionBall n t w) :
    ¬Has (wordBallMask n t w) (binIndex xs) := by
  intro h
  obtain ⟨ys, hy, hi⟩ := (ballMask_spec (List.ofFn w) (n - t) (binIndex xs)).mp h
  have he := binIndex_injective_same_length ((mem_subsequencesOfLength_iff.mp hy).1.trans hlen.symm) hi
  exact hxs (he ▸ hy)

theorem route_ball {n t : Nat} {m : Model} (hm : Valid n t m)
    (hzero : binIndex (zeroOutput n t) = 0)
    (hone : binIndex (oneOutput n t) = 2 ^ (n - t) - 1)
    {B : Finset (List Bool)} (hB : B ∈ admissibleBalls n t) :
    ∃ (w : Word n) (i : Nat), B = deletionBall n t w ∧ i < m.size ∧ ball m i ≠ 0 ∧
      (ball m i &&& wordBallMask n t w) = ball m i := by
  obtain ⟨hx, hzeroNot, honeNot⟩ := Finset.mem_filter.mp hB
  obtain ⟨w, _, rfl⟩ := Finset.mem_image.mp hx
  let x := binIndex (List.ofFn w)
  have hx : x < 2 ^ n := by simpa [x] using binIndex_lt (List.ofFn w)
  have hw : wordFromNat n x = w := wordFromNat_binIndex w
  have hz : (wordBallMask n t w).testBit 0 = false := by
    rw [← hzero]
    exact Bool.eq_false_iff.mpr (deletionMask_avoids (by simp [zeroOutput]) hzeroNot)
  have ho : (wordBallMask n t w).testBit (2 ^ (n - t) - 1) = false := by
    rw [← hone]
    exact Bool.eq_false_iff.mpr (deletionMask_avoids (by simp [oneOutput]) honeNot)
  have h := hm.routes x hx
  refine ⟨w, m.rank x, rfl, ?_⟩
  simpa [routeOK, wordMask_correct, hw, hz, ho, and_assoc] using h

theorem noBallClique {n t k : Nat} {m : Model} (hm : Valid n t m)
    (hzero : binIndex (zeroOutput n t) = 0)
    (hone : binIndex (oneOutput n t) = 2 ^ (n - t) - 1)
    (hbound : ∀ C : Finset Nat, Covers (active m) C → Packing m C → C.card < k) :
    NoBallClique n t k := by
  classical
  intro S hS
  have locate (B : {B // B ∈ S}) := route_ball hm hzero hone (hS.1 B.property)
  choose w f hword hsize hnonzero hincl using locate
  have hshare (a b : {B // B ∈ S}) (hne : a ≠ b) : ball m (f a) &&& ball m (f b) = 0 := by
    have hd := hS.2 a.property b.property (fun he => hne (Subtype.ext he))
    rw [hword a, hword b] at hd
    have hmasks := disjoint_wordBallMask hd
    apply Nat.eq_of_testBit_eq
    intro i
    rw [Nat.zero_testBit]
    apply Bool.eq_false_iff.mpr
    intro h
    obtain ⟨ha, hb⟩ := has_cap.mp h
    have aw : Has (ball m (f a) &&& wordBallMask n t (w a)) i := (hincl a).symm ▸ ha
    have bw : Has (ball m (f b) &&& wordBallMask n t (w b)) i := (hincl b).symm ▸ hb
    have hw := has_cap.mpr ⟨(has_cap.mp aw).2, (has_cap.mp bw).2⟩
    simp [hmasks, Has] at hw
  have hinj : Function.Injective f := by
    intro a b he
    by_contra hne
    have hd := hshare a b hne
    rw [← he, Nat.and_self] at hd
    exact hnonzero a hd
  let C := S.attach.image f
  have hcard : C.card = S.card := by
    rw [Finset.card_image_of_injective _ hinj, Finset.card_attach]
  rw [← hcard]
  apply hbound C
  · intro i hi
    obtain ⟨a, _, rfl⟩ := Finset.mem_image.mp hi
    exact (has_below _ _).mpr (hsize a)
  · intro i hi j hj hn
    obtain ⟨a, _, rfl⟩ := Finset.mem_image.mp hi
    obtain ⟨b, _, rfl⟩ := Finset.mem_image.mp hj
    exact hshare a b (fun he => hn (congrArg f he))

end BinaryDeletion.Residual
