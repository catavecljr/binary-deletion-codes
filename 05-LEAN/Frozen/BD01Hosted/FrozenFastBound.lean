import BinaryDeletionFormalization.FrozenBalls
import BinaryDeletionFormalization.FrozenGraphCertificate
import FrozenFast

namespace BinaryDeletion.FrozenFast

open CliqueSearch FrozenGraph Frozen

private theorem output_bit {n t : Nat} {w : Word n} {xs : List Bool}
    (hlen : xs.length = n - t) :
    Has (wordBallMask n t w) (binIndex xs) ↔ xs ∈ deletionBall n t w := by
  constructor
  · intro hh
    obtain ⟨ys, hy, hi⟩ := (ballMask_spec (List.ofFn w) (n-t) (binIndex xs)).mp hh
    have he := binIndex_injective_same_length ((mem_subsequencesOfLength_iff.mp hy).1.trans hlen.symm) hi
    exact he ▸ hy
  · intro hx
    exact (ballMask_spec _ _ _).mpr ⟨xs, hx, rfl⟩

/-- The candidate table provides an exact mask for every admissible deletion ball. -/
private theorem locate {n t : Nat}
    (zeroIndex : binIndex (zeroOutput n t) = 0)
    (oneIndex : binIndex (oneOutput n t) = 2 ^ (n - t) - 1)
    {size : Nat} {mask : Nat → Nat} (loc : ∀ b,
    (∃ w : Word n, wordBallMask n t w = b) ∧ retainedMask n t b = true →
    ∃ i < size, mask i = b) {B : Finset (List Bool)} (hB : B ∈ admissibleBalls n t) :
    ∃ (w : Word n) (i : Nat), B = deletionBall n t w ∧ i < size ∧ mask i = wordBallMask n t w := by
  obtain ⟨hx, hz, ho⟩ := Finset.mem_filter.mp hB
  obtain ⟨w, _, rfl⟩ := Finset.mem_image.mp hx
  have hz' : (wordBallMask n t w).testBit 0 = false := by
    rw [← zeroIndex]
    exact Bool.eq_false_iff.mpr (fun h => hz ((output_bit (by simp [zeroOutput])).mp h))
  have ho' : (wordBallMask n t w).testBit (2 ^ (n - t) - 1) = false := by
    rw [← oneIndex]
    exact Bool.eq_false_iff.mpr (fun h => ho ((output_bit (by simp [oneOutput])).mp h))
  obtain ⟨i, hi, he⟩ := loc (wordBallMask n t w)
    ⟨⟨w, rfl⟩, by
      unfold retainedMask
      rw [hz', ho']
      decide⟩
  exact ⟨w, i, rfl, hi, he⟩

/-- Coverage and disjoint-mask adjacency transport mathematical cliques to the checked graph. -/
private theorem bound_of_checked_rows {n t k size : Nat} {mask row : Nat → Nat}
    (zeroIndex : binIndex (zeroOutput n t) = 0)
    (oneIndex : binIndex (oneOutput n t) = 2 ^ (n - t) - 1)
    (loc : ∀ b, (∃ w : Word n, wordBallMask n t w = b) ∧ retainedMask n t b = true →
      ∃ i < size, mask i = b)
    (edges : ∀ i < size, ∀ j < size, i ≠ j → mask i &&& mask j = 0 → Has (row i) j)
    (hsearch : ∀ C : Finset Nat, (∀ i ∈ C, i < size) → Clique row C → C.card < k) : NoBallClique n t k := by
  classical
  intro S hS
  have route (b : {B // B ∈ S}) := locate zeroIndex oneIndex loc (hS.1 b.property)
  choose w f hw hi he using route
  have hd (x y : {B // B ∈ S}) (hne : x ≠ y) : mask (f x) &&& mask (f y) = 0 := by
    have h := hS.2 x.property y.property (fun eq => hne (Subtype.ext eq))
    rw [hw x, hw y] at h
    rw [he x, he y]
    exact disjoint_wordBallMask h
  have inj : Function.Injective f := by
    intro x y hf
    by_contra hne
    have h := hd x y hne
    rw [← hf, Nat.and_self] at h
    have hzero : wordBallMask n t (w x) = 0 := (he x).symm.trans h
    obtain ⟨v, hv⟩ := deletionBall_nonempty n t (w x)
    have hb := (ballMask_spec (List.ofFn (w x)) (n-t) (binIndex v)).mpr ⟨v, hv, rfl⟩
    change Has (wordBallMask n t (w x)) (binIndex v) at hb
    simp [hzero, Has] at hb
  let C := S.attach.image f
  have hsize : C.card = S.card := by
    rw [Finset.card_image_of_injective _ inj, Finset.card_attach]
  rw [← hsize]
  apply hsearch C
  · intro i h
    obtain ⟨x, _, rfl⟩ := Finset.mem_image.mp h
    exact hi x
  · intro i h j hj hne
    obtain ⟨x, _, rfl⟩ := Finset.mem_image.mp h
    obtain ⟨y, _, rfl⟩ := Finset.mem_image.mp hj
    exact edges _ (hi x) _ (hi y) hne (hd x y (fun eq => hne (congrArg f eq)))

/-- A checked permutation and exact edge rows transport a replay bound. The
degree certificate separately establishes the prescribed ordering. -/
theorem bound_from_exact_rows {n t k size : Nat} {mask order inverse degree row : Nat → Nat}
    (zeroIndex : binIndex (zeroOutput n t) = 0)
    (oneIndex : binIndex (oneOutput n t) = 2 ^ (n-t) - 1)
    (loc : ∀ b, (∃ w : Word n, wordBallMask n t w = b) ∧ retainedMask n t b = true →
      ∃ j < size, mask j = b)
    (ranks : ∀ i < size, FrozenGraphCertificate.checkRank order inverse degree size i = true)
    (cells : ∀ i < size, ∀ j < size, (row i).testBit j = FrozenGraphCertificate.edge mask order i j)
    (hsearch : ∀ C : Finset Nat, (∀ i ∈ C, i < size) → Clique row C → C.card < k) :
    NoBallClique n t k := by
  apply bound_of_checked_rows (mask := fun i => mask (order i)) zeroIndex oneIndex _ _ hsearch
  · intro b hb
    obtain ⟨j, hj, he⟩ := loc b hb
    obtain ⟨i, hi, ho⟩ := FrozenGraphCertificate.order_surjective ranks hj
    exact ⟨i, hi, by rw [ho, he]⟩
  · intro i hi j hj hn hd
    change (row i).testBit j = true
    rw [cells i hi j hj]
    simp [FrozenGraphCertificate.edge, hn, hd]

/-- For supplied rows the same check additionally certifies their degrees and the frozen tie order. -/
theorem bound_of_frozen_graph_certificate {n t k size : Nat} {mask order inverse degree row : Nat → Nat}
    (zeroIndex : binIndex (zeroOutput n t) = 0)
    (oneIndex : binIndex (oneOutput n t) = 2 ^ (n - t) - 1)
    (loc : ∀ b, (∃ w : Word n, wordBallMask n t w = b) ∧ retainedMask n t b = true →
      ∃ j < size, mask j = b)
    (ranks : ∀ i < size, FrozenGraphCertificate.checkRank order inverse degree size i = true)
    (degrees : ∀ i < size, FrozenGraphCertificate.checkDegree row degree size i = true)
    (cells : ∀ i < size, ∀ j < size, (row i).testBit j = FrozenGraphCertificate.edge mask order i j)
    (hsearch : ∀ C : Finset Nat, (∀ i ∈ C, i < size) → Clique row C → C.card < k) :
    NoBallClique n t k ∧ ∀ i < size,
      degree i = (List.range size).countP (FrozenGraphCertificate.edge mask order i) ∧
      (i + 1 < size → FrozenGraphCertificate.Earlier order degree i (i + 1)) := by
  constructor
  · exact bound_from_exact_rows zeroIndex oneIndex loc ranks cells hsearch
  · intro i hi
    exact ⟨FrozenGraphCertificate.degree_sound (degrees i hi) (cells i hi),
      (FrozenGraphCertificate.rank_sound (ranks i hi)).2.2.2.2⟩

end BinaryDeletion.FrozenFast
