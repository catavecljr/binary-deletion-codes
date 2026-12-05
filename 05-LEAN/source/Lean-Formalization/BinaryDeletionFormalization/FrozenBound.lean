module

public import BinaryDeletionFormalization.FrozenBalls
public import BinaryDeletionFormalization.FrozenGraphCertificate
public import BinaryDeletionFormalization.FrozenTree

@[expose] public section

namespace BinaryDeletion.Frozen

open CliqueSearch FrozenGraph

private theorem mem_ordered (a : Array Nat) (b : Nat) : b ∈ orderedMasks a ↔ b ∈ a := by
  simp only [orderedMasks, List.mem_toArray, List.mem_map]
  constructor
  · rintro ⟨i, hi, rfl⟩
    have hs := (permutation_mem a i).mp hi
    simpa [hs] using (Array.getElem_mem (xs := a) (i := i) hs)
  · intro hb
    obtain ⟨i, hi, he⟩ := Array.getElem_of_mem hb
    exact ⟨i, (permutation_mem a i).mpr hi, by simpa [hi] using he⟩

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
private theorem locate {size : Nat} {mask : Nat → Nat} (loc : ∀ b,
    (∃ w : Word 14, wordBallMask 14 5 w = b) ∧ retainedMask 14 5 b = true →
    ∃ i < size, mask i = b) {B : Finset (List Bool)} (hB : B ∈ admissibleBalls 14 5) :
    ∃ (w : Word 14) (i : Nat), B = deletionBall 14 5 w ∧ i < size ∧ mask i = wordBallMask 14 5 w := by
  obtain ⟨hx, hz, ho⟩ := Finset.mem_filter.mp hB
  obtain ⟨w, _, rfl⟩ := Finset.mem_image.mp hx
  have zeroIndex : binIndex (zeroOutput 14 5) = 0 := by decide +kernel
  have oneIndex : binIndex (oneOutput 14 5) = 2 ^ (14 - 5) - 1 := by decide +kernel
  have hz' : (wordBallMask 14 5 w).testBit 0 = false := by
    rw [← zeroIndex]
    exact Bool.eq_false_iff.mpr (fun h => hz ((output_bit (by simp [zeroOutput])).mp h))
  have ho' : (wordBallMask 14 5 w).testBit (2 ^ (14 - 5) - 1) = false := by
    rw [← oneIndex]
    exact Bool.eq_false_iff.mpr (fun h => ho ((output_bit (by simp [oneOutput])).mp h))
  obtain ⟨i, hi, he⟩ := loc (wordBallMask 14 5 w)
    ⟨⟨w, rfl⟩, by
      unfold retainedMask
      rw [hz', ho']
      decide⟩
  exact ⟨w, i, rfl, hi, he⟩

/-- Coverage and disjoint-mask adjacency transport mathematical cliques to the checked graph. -/
theorem bd04_bound_of_checked_rows {size used : Nat} {mask row : Nat → Nat} {bytes : Array UInt8}
    (loc : ∀ b, (∃ w : Word 14, wordBallMask 14 5 w = b) ∧ retainedMask 14 5 b = true →
      ∃ i < size, mask i = b)
    (edges : ∀ i < size, ∀ j < size, i ≠ j → mask i &&& mask j = 0 → Has (row i) j)
    (htree : FrozenTree.replayIndexed row size 5 bytes = some used) : NoBallClique 14 5 5 := by
  classical
  intro S hS
  have route (b : {B // B ∈ S}) := locate loc (hS.1 b.property)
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
    have hzero : wordBallMask 14 5 (w x) = 0 := (he x).symm.trans h
    obtain ⟨v, hv⟩ := deletionBall_nonempty 14 5 (w x)
    have hb := (ballMask_spec (List.ofFn (w x)) (14-5) (binIndex v)).mpr ⟨v, hv, rfl⟩
    change Has (wordBallMask 14 5 (w x)) (binIndex v) at hb
    simp [hzero, Has] at hb
  let C := S.attach.image f
  have hsize : C.card = S.card := by
    rw [Finset.card_image_of_injective _ inj, Finset.card_attach]
  rw [← hsize]
  apply FrozenTree.replayIndexed_sound htree C
  · intro i h
    obtain ⟨x, _, rfl⟩ := Finset.mem_image.mp h
    exact hi x
  · intro i h j hj hne
    obtain ⟨x, _, rfl⟩ := Finset.mem_image.mp h
    obtain ⟨y, _, rfl⟩ := Finset.mem_image.mp hj
    exact edges _ (hi x) _ (hi y) hne (hd x y (fun eq => hne (congrArg f eq)))

/-- The direct graph constructor establishes the indexed premises without an external row table. -/
theorem bd04_noBallClique_of_rowMembership {raw : List Nat} {bytes : Array UInt8} {used : Nat}
    (hrows : ∀ b, b ∈ raw ↔ (∃ w : Word 14, wordBallMask 14 5 w = b) ∧ retainedMask 14 5 b = true)
    (htree : FrozenTree.replay (rows (orderedMasks raw.toArray)) 5 bytes = some used) :
    NoBallClique 14 5 5 := by
  let a := orderedMasks raw.toArray
  apply bd04_bound_of_checked_rows (size := a.size) (mask := fun i => a[i]!)
    (row := FrozenTree.rowAt (rows a)) (bytes := bytes) (used := used)
  · intro b hb
    have hm := (mem_ordered raw.toArray b).mpr (by simpa using (hrows b).mpr hb)
    obtain ⟨i, hi, he⟩ := Array.getElem_of_mem hm
    exact ⟨i, hi, by simpa [a, hi] using he⟩
  · intro i hi j hj hn hd
    apply (has_row a ⟨i, hi⟩ j).mpr
    exact ⟨hj, by simpa [adjacent, hn] using hd⟩
  · simpa [FrozenTree.replayIndexed, FrozenTree.replay, rows, a] using htree

/-- For supplied rows the same check additionally certifies their degrees and the frozen tie order. -/
theorem bd04_of_graph_certificate {size used : Nat} {mask order inverse degree row : Nat → Nat}
    {bytes : Array UInt8}
    (loc : ∀ b, (∃ w : Word 14, wordBallMask 14 5 w = b) ∧ retainedMask 14 5 b = true →
      ∃ j < size, mask j = b)
    (ranks : ∀ i < size, FrozenGraphCertificate.checkRank order inverse degree size i = true)
    (degrees : ∀ i < size, FrozenGraphCertificate.checkDegree row degree size i = true)
    (cells : ∀ i < size, ∀ j < size, (row i).testBit j = FrozenGraphCertificate.edge mask order i j)
    (htree : FrozenTree.replayIndexed row size 5 bytes = some used) :
    NoBallClique 14 5 5 ∧ ∀ i < size,
      degree i = (List.range size).countP (FrozenGraphCertificate.edge mask order i) ∧
      (i + 1 < size → FrozenGraphCertificate.Earlier order degree i (i + 1)) := by
  constructor
  · apply bd04_bound_of_checked_rows (mask := fun i => mask (order i)) _ _ htree
    · intro b hb
      obtain ⟨j, hj, he⟩ := loc b hb
      obtain ⟨i, hi, ho⟩ := FrozenGraphCertificate.order_surjective ranks hj
      exact ⟨i, hi, by rw [ho, he]⟩
    · intro i hi j hj hn hd
      change (row i).testBit j = true
      rw [cells i hi j hj]
      simp [FrozenGraphCertificate.edge, hn, hd]
  · intro i hi
    exact ⟨FrozenGraphCertificate.degree_sound (degrees i hi) (cells i hi),
      (FrozenGraphCertificate.rank_sound (ranks i hi)).2.2.2.2⟩

theorem bd04_noBallClique_of_replay {raw : List Nat} {bytes : Array UInt8} {used : Nat}
    (hrows : checkBallRows 14 5 raw = true)
    (htree : FrozenTree.replay (rows (orderedMasks raw.toArray)) 5 bytes = some used) :
    NoBallClique 14 5 5 :=
  bd04_noBallClique_of_rowMembership (mem_iff_of_checkBallRows hrows) htree

end BinaryDeletion.Frozen
