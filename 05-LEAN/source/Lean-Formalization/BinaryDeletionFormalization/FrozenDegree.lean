module

public import BinaryDeletionFormalization.FrozenGraphCertificate

@[expose] public section

namespace BinaryDeletion.FrozenDegree

/-- The exact bit count used in the frozen graph's degree predicate. -/
def bitCount (width value : Nat) : Nat := (List.range width).countP value.testBit

private theorem bitCount_split (lo hi value : Nat) :
    bitCount (lo + hi) value = bitCount lo value + bitCount hi (value >>> lo) := by
  have shifted : (value >>> lo).testBit = fun j => value.testBit (lo + j) := by
    funext j
    exact Nat.testBit_shiftRight value
  simp only [bitCount, List.range_add, List.countP_append, List.countP_map,
    Function.comp_def, shifted]

private theorem bitCount_mod (width value : Nat) :
    bitCount width (value % 2 ^ width) = bitCount width value := by
  unfold bitCount
  apply List.countP_congr
  intro j hj
  simp [Nat.testBit_mod_two_pow, List.mem_range.mp hj]

private theorem bitCount_join (w z low high : Nat) (lt : low < 2 ^ w) :
    bitCount (w + z) (low + 2 ^ w * high) = bitCount w low + bitCount z high := by
  rw [bitCount_split, ← bitCount_mod w (low + 2 ^ w * high),
    Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt lt,
    Nat.shiftRight_eq_div_pow, Nat.add_mul_div_left _ _ (Nat.two_pow_pos _),
    Nat.div_eq_of_lt lt, Nat.zero_add]

/-- The least-significant run contains zeros, then zeros and ones alternate. -/
def fill (ones : Bool) (n : Nat) : Nat := if ones then 2 ^ n - 1 else 0

private theorem fill_lt (b : Bool) (n : Nat) : fill b n < 2 ^ n := by
  have positive := Nat.two_pow_pos n
  cases b <;> simp only [fill, Bool.false_eq_true, if_false, if_true] <;> omega

private theorem fill_count (ones : Bool) (n : Nat) :
    bitCount n (fill ones n) = (if ones then n else 0) := by
  cases ones with
  | false =>
    have z : (0 : Nat).testBit = fun _ => false := by funext i; simp
    simp [bitCount, fill, z]
  | true =>
    have allOnes : (List.range n).countP (2 ^ n - 1 : Nat).testBit =
        (List.range n).countP (fun _ => true) := by
      apply List.countP_congr
      intro i hi
      simp [Nat.testBit_two_pow_sub_one, List.mem_range.mp hi]
    simpa [bitCount, fill] using allOnes

structure RunSummary where
  width : Nat
  value : Nat
  count : Nat

def summarize (ones : Bool) : List Nat → RunSummary
  | [] => ⟨0, 0, 0⟩
  | n :: ns =>
    let rest := summarize (!ones) ns
    ⟨n + rest.width, fill ones n + 2 ^ n * rest.value,
      (if ones then n else 0) + rest.count⟩

theorem summarize_correct (ones : Bool) (runs : List Nat) :
    bitCount (summarize ones runs).width (summarize ones runs).value =
      (summarize ones runs).count := by
  induction runs generalizing ones with
  | nil => rfl
  | cons n ns ih =>
    change bitCount (n + (summarize (!ones) ns).width)
      (fill ones n + 2 ^ n * (summarize (!ones) ns).value) =
      (if ones then n else 0) + (summarize (!ones) ns).count
    rw [bitCount_join _ _ _ _ (fill_lt ones n), fill_count, ih]

def accepts (width bits count : Nat) (runs : List Nat) : Bool :=
  let s := summarize false runs
  decide (s.width = width ∧ s.value = bits ∧ s.count = count)

theorem degree_of_runs {n i : Nat} {row degree : Nat → Nat} {runs : List Nat}
    (checked : accepts n (row i) (degree i) runs = true) :
    FrozenGraphCertificate.checkDegree row degree n i = true := by
  have h : (summarize false runs).width = n ∧ (summarize false runs).value = row i ∧
      (summarize false runs).count = degree i := of_decide_eq_true checked
  have count := summarize_correct false runs
  rw [h.1, h.2.1, h.2.2] at count
  exact decide_eq_true count.symm

example : accepts 6 14 3 [1, 3, 2] = true := by decide +kernel
example : accepts 6 14 4 [1, 3, 2] = false := by decide +kernel
example : accepts 6 15 3 [1, 3, 2] = false := by decide +kernel
example : accepts 5 14 3 [1, 3, 2] = false := by decide +kernel

end BinaryDeletion.FrozenDegree
