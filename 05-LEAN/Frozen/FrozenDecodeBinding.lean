import BinaryDeletionFormalization.FrozenBalls
import FrozenInputOrder

namespace BinaryDeletion.Frozen.BD04

/-- A fixed-width little-endian record, including high zero bytes. -/
private def digits : Nat → Nat → List UInt8
  | 0, _ => []
  | k + 1, v => v.toUInt8 :: digits k (v / 256)

private theorem digits_length (width value : Nat) :
    (digits width value).length = width := by
  induction width generalizing value with
  | zero => rfl
  | succ k ih => simp [digits, ih]

private theorem value_digits (width value : Nat) (bound : value < 256 ^ width) :
    littleEndianValue (digits width value) = value := by
  induction width generalizing value with
  | zero =>
    have hv : value = 0 := by simpa using bound
    simp [digits, littleEndianValue, hv]
  | succ k ih =>
    have high : value / 256 < 256 ^ k := (Nat.div_lt_iff_lt_mul (by decide : 0 < 256)).mpr
      (by simpa only [Nat.pow_succ] using bound)
    change value % 256 + 256 * littleEndianValue (digits k (value / 256)) = value
    rw [ih (value / 256) high]
    exact Nat.mod_add_div value 256

private theorem bytes_appendLE (width value : Nat) (acc : ByteArray) :
    (appendLE width value acc).data.toList = acc.data.toList ++ digits width value := by
  induction width generalizing value acc with
  | zero => simp [appendLE, digits]
  | succ k ih =>
    rw [appendLE, ih]
    have push : (acc.push value.toUInt8).data.toList = acc.data.toList ++ [value.toUInt8] := by
      cases acc
      simp [ByteArray.push]
    simp [push, digits, List.append_assoc]

private theorem bytes_fold (width : Nat) (rows : List Nat) (acc : ByteArray) :
    (rows.foldl (fun a v => appendLE width v a) acc).data.toList =
      acc.data.toList ++ (rows.map (digits width)).flatten := by
  induction rows generalizing acc with
  | nil => simp
  | cons v vs ih =>
    simp [List.foldl, ih, bytes_appendLE, List.append_assoc]

private theorem values_of_records (width : Nat) (rows : List Nat)
    (bounded : ∀ b ∈ rows, b < 256 ^ width) :
    (rows.map (digits width)).map littleEndianValue = rows := by
  induction rows with
  | nil => rfl
  | cons b bs ih =>
    have hb := value_digits width b (bounded b (by simp))
    have hs : ∀ v ∈ bs, v < 256 ^ width := fun v hv => bounded v (by simp [hv])
    simp only [List.map_cons, hb, ih hs]

/-- Decode an arbitrary list of bounded rows. Proving this with symbolic rows keeps
the kernel from normalizing the concrete file during elaboration. -/
private theorem decode_packed_rows (rows : List Nat) (bounded : ∀ b ∈ rows, b < 256 ^ 64) :
    decodeBallRecords 64 (rows.foldl (fun acc word => appendLE 64 word acc) ByteArray.empty) =
      some rows := by
  have bytes : (rows.foldl (fun acc word => appendLE 64 word acc) ByteArray.empty).data.toList =
      (rows.map (digits 64)).flatten := by
    exact (bytes_fold 64 rows ByteArray.empty).trans (by rfl)
  have widths : ∀ r ∈ rows.map (digits 64), r.length = 64 := by
    intro r hr
    obtain ⟨v, _, rfl⟩ := List.mem_map.mp hr
    exact digits_length 64 v
  rw [decodeBallRecords, bytes, decodeFixed_flatten 64 (by decide) _ widths,
    values_of_records 64 rows bounded]

theorem decode_frozen_ballBytes (bounded : ∀ b ∈ boundRows, b < 256 ^ 64) :
    decodeBallRecords 64 ballBytes = some boundRows :=
  decode_packed_rows boundRows bounded

/-- Equivalent indexed premise, suitable for checking the 9,438 concrete rows in chunks. -/
theorem decode_frozen_ballBytes_of_index
    (bounded : ∀ i < 9438, ballAt i < 256 ^ 64) :
    decodeBallRecords 64 ballBytes = some boundRows := by
  apply decode_frozen_ballBytes
  intro b hb
  obtain ⟨i, hi, he⟩ := (boundRows_index b).mp hb
  exact he ▸ bounded i hi

#check decode_frozen_ballBytes_of_index
#print axioms decode_frozen_ballBytes_of_index

private theorem bounded_by_last (f : Fin 9438 → Nat) (order : StrictMono f)
    (last : f ⟨9437, by decide⟩ < 256 ^ 64) (i : Fin 9438) : f i < 256 ^ 64 := by
  have leIndex : i ≤ ⟨9437, by decide⟩ := by
    change i.val ≤ 9437
    have := i.isLt
    omega
  exact Nat.lt_of_le_of_lt (order.monotone leIndex) last

/-- The greatest of the 9,438 strictly ordered masks fits the record width. -/
private theorem lastRowFits : ballAt 9437 < 256 ^ 64 := by decide +kernel

theorem frozenRowsFit (i : Nat) (hi : i < 9438) : ballAt i < 256 ^ 64 :=
  bounded_by_last (fun k : Fin 9438 => ballAt k.val) frozenIndexOrder lastRowFits ⟨i, hi⟩

theorem decode_frozen_file : decodeBallRecords 64 ballBytes = some boundRows :=
  decode_frozen_ballBytes_of_index frozenRowsFit

#check decode_frozen_file
#print axioms decode_frozen_file

end BinaryDeletion.Frozen.BD04
