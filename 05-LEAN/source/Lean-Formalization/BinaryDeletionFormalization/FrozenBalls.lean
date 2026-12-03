module

public import BinaryDeletionFormalization.ResidualModel

@[expose] public section

namespace BinaryDeletion.Frozen

/-- The first byte contributes the eight least significant bits. -/
def littleEndianValue : List UInt8 → Nat
  | [] => 0
  | b :: bs => b.toNat + 256 * littleEndianValue bs

/-- Consume exactly `width` bytes and retain the unread suffix. -/
def readBallRecord : Nat → List UInt8 → Option (Nat × List UInt8)
  | 0, bs => some (0, bs)
  | _ + 1, [] => none
  | k + 1, b :: bs =>
    match readBallRecord k bs with
    | none => none
    | some (v, tail) => some (b.toNat + 256 * v, tail)

theorem readBallRecord_append (bytes tail : List UInt8) :
    readBallRecord bytes.length (bytes ++ tail) = some (littleEndianValue bytes, tail) := by
  induction bytes with
  | nil => rfl
  | cons b bs ih => simp [readBallRecord, littleEndianValue, ih]

def readBallRecords (width : Nat) : Nat → List UInt8 → List Nat → Option (List Nat)
  | 0, [], acc => some acc.reverse
  | 0, _ :: _, _ => none
  | k + 1, bs, acc =>
    match readBallRecord width bs with
    | none => none
    | some (value, tail) => readBallRecords width k tail (value :: acc)

/-- The positive width is part of the format. A partial final record is rejected. -/
def decodeFixed (width : Nat) (bytes : List UInt8) : Option (List Nat) :=
  if width = 0 then none else
    if bytes.length % width = 0 then readBallRecords width (bytes.length / width) bytes []
    else none

def decodeBallRecords (width : Nat) (bytes : ByteArray) : Option (List Nat) :=
  decodeFixed width bytes.data.toList

theorem decodeFixed_misaligned (width : Nat) (bytes : List UInt8)
    (h : bytes.length % width ≠ 0) : decodeFixed width bytes = none := by
  by_cases hz : width = 0 <;> simp [decodeFixed, hz, h]

private theorem readBallRecords_flatten (width : Nat) (rows : List (List UInt8))
    (h : ∀ row ∈ rows, row.length = width) (acc : List Nat) :
    readBallRecords width rows.length rows.flatten acc =
      some (acc.reverse ++ rows.map littleEndianValue) := by
  induction rows generalizing acc with
  | nil => simp [readBallRecords]
  | cons r rs ih =>
    have hr : r.length = width := h r (by simp)
    have ht : ∀ row ∈ rs, row.length = width := fun row hm => h row (by simp [hm])
    have head : readBallRecord width (r ++ rs.flatten) =
        some (littleEndianValue r, rs.flatten) := hr ▸ readBallRecord_append r rs.flatten
    simp [readBallRecords, head, ih ht, List.append_assoc]

private theorem length_flatten_fixed (width : Nat) (rows : List (List UInt8))
    (h : ∀ row ∈ rows, row.length = width) : rows.flatten.length = rows.length * width := by
  induction rows with
  | nil => simp
  | cons r rs ih =>
    have hr : r.length = width := h r (by simp)
    have ht : ∀ row ∈ rs, row.length = width := fun row hm => h row (by simp [hm])
    simp [hr, ih ht, Nat.succ_mul, Nat.add_comm]

/-- Decoding concatenated fixed-width records returns their values in file order. -/
theorem decodeFixed_flatten (width : Nat) (hw : 0 < width) (rows : List (List UInt8))
    (h : ∀ row ∈ rows, row.length = width) :
    decodeFixed width rows.flatten = some (rows.map littleEndianValue) := by
  simp [decodeFixed, Nat.ne_of_gt hw, length_flatten_fixed width rows h,
    Nat.mul_div_cancel _ hw, readBallRecords_flatten width rows h]

/-- Constant outputs have a reserved place in the deletion-code reduction. -/
def retainedMask (n t ball : Nat) : Bool :=
  !(ball.testBit 0 || ball.testBit (2 ^ (n - t) - 1))

def uniqueRuns : List Nat → List Nat
  | [] => []
  | [a] => [a]
  | a :: b :: tail =>
    if a = b then uniqueRuns (b :: tail) else a :: uniqueRuns (b :: tail)

private theorem mem_uniqueRuns (v : Nat) : ∀ xs : List Nat, v ∈ uniqueRuns xs ↔ v ∈ xs
  | [] => by simp [uniqueRuns]
  | [a] => by simp [uniqueRuns]
  | a :: b :: tail => by
    by_cases h : a = b
    · subst a
      simp only [uniqueRuns, if_pos rfl, mem_uniqueRuns v (b :: tail), List.mem_cons]
      constructor
      · exact Or.inr
      · rintro (hv | hv)
        · exact Or.inl hv
        · exact hv
    · simp only [uniqueRuns, if_neg h, List.mem_cons, mem_uniqueRuns v (b :: tail)]

/-- Enumerate the masks of all words, keep precisely the admissible masks, and
    put the distinct representatives in the numeric order of the frozen rows. -/
def candidateMasks (n t : Nat) : List Nat :=
  let masks := (List.range (2 ^ n)).map (Residual.wordMask n t)
  uniqueRuns ((masks.filter (retainedMask n t)).mergeSort)

def checkBallRows (n t : Nat) (rows : List Nat) : Bool := rows == candidateMasks n t

/-- The equality test checks both coverage of words and provenance of rows. -/
theorem mem_iff_of_checkBallRows {n t : Nat} {rows : List Nat}
    (h : checkBallRows n t rows = true) (b : Nat) :
    b ∈ rows ↔ (∃ w : Word n, wordBallMask n t w = b) ∧ retainedMask n t b = true := by
  have he : rows = candidateMasks n t := beq_iff_eq.mp h
  rw [he]
  simp only [candidateMasks, mem_uniqueRuns, List.mem_mergeSort, List.mem_filter,
    List.mem_map, List.mem_range]
  constructor
  · rintro ⟨⟨i, _, hi⟩, hb⟩
    exact ⟨⟨wordFromNat n i, (Residual.wordMask_correct n t i).symm.trans hi⟩, hb⟩
  · rintro ⟨⟨w, hw⟩, hb⟩
    let i := binIndex (List.ofFn w)
    have hi : i < 2 ^ n := by simpa [i] using binIndex_lt (List.ofFn w)
    refine ⟨⟨i, hi, ?_⟩, hb⟩
    simpa [Residual.wordMask_correct, i, wordFromNat_binIndex] using hw

end BinaryDeletion.Frozen
