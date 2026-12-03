module

public import BinaryDeletionFormalization.FrozenBalls
public import BinaryDeletionFormalization.FrozenGraph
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
private theorem locate {raw : List Nat} (hrows : ∀ b, b ∈ raw ↔
    (∃ w : Word 14, wordBallMask 14 5 w = b) ∧ retainedMask 14 5 b = true)
    {B : Finset (List Bool)} (hB : B ∈ admissibleBalls 14 5) :
    ∃ (w : Word 14) (i : Nat), B = deletionBall 14 5 w ∧
      i < (orderedMasks raw.toArray).size ∧ (orderedMasks raw.toArray)[i]! = wordBallMask 14 5 w := by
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
  have hin := (hrows (wordBallMask 14 5 w)).mpr
    ⟨⟨w, rfl⟩, by unfold retainedMask; rw [hz', ho']⟩
  have hm := (mem_ordered raw.toArray (wordBallMask 14 5 w)).mpr (by simpa using hin)
  obtain ⟨i, hi, he⟩ := Array.getElem_of_mem hm
  exact ⟨w, i, rfl, hi, by simpa [hi] using he⟩

/-- Links decoded candidate identity and the byte-driven check to the mathematical bound. -/
theorem bd04_noBallClique_of_rowMembership {raw : List Nat} {bytes : Array UInt8} {used : Nat}
    (hrows : ∀ b, b ∈ raw ↔ (∃ w : Word 14, wordBallMask 14 5 w = b) ∧ retainedMask 14 5 b = true)
    (htree : FrozenTree.replay (rows (orderedMasks raw.toArray)) 5 bytes = some used) :
    NoBallClique 14 5 5 := by
  classical
  let a := orderedMasks raw.toArray
  intro S hS
  have route (b : {B // B ∈ S}) := locate hrows (hS.1 b.property)
  choose w f hw hi he using route
  have hd (x y : {B // B ∈ S}) (hne : x ≠ y) : a[f x]! &&& a[f y]! = 0 := by
    have h := hS.2 x.property y.property (fun eq => hne (Subtype.ext eq))
    rw [hw x, hw y] at h
    change (orderedMasks raw.toArray)[f x]! &&& (orderedMasks raw.toArray)[f y]! = 0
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
  apply FrozenTree.replay_sound htree C
  · intro i h
    obtain ⟨x, _, rfl⟩ := Finset.mem_image.mp h
    simpa [rows, a] using hi x
  · intro i h j hj hne
    obtain ⟨x, _, rfl⟩ := Finset.mem_image.mp h
    obtain ⟨y, _, rfl⟩ := Finset.mem_image.mp hj
    apply (has_row a ⟨f x, hi x⟩ (f y)).mpr
    exact ⟨hi y, by simp [adjacent, hne, hd x y (fun eq => hne (congrArg f eq))]⟩

theorem bd04_noBallClique_of_replay {raw : List Nat} {bytes : Array UInt8} {used : Nat}
    (hrows : checkBallRows 14 5 raw = true)
    (htree : FrozenTree.replay (rows (orderedMasks raw.toArray)) 5 bytes = some used) :
    NoBallClique 14 5 5 :=
  bd04_noBallClique_of_rowMembership (mem_iff_of_checkBallRows hrows) htree

end BinaryDeletion.Frozen
