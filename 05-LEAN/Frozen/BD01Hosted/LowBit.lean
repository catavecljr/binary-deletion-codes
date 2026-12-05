import FrozenFast

namespace BinaryDeletion.FrozenFast

private theorem lowRemainder {p i : Nat}
    (hi : p.testBit i = true) (before : ∀ j < i, p.testBit j = false) :
    p % 2^(i+1) = 2^i := by
  apply Nat.eq_of_testBit_eq
  intro j
  rw [Nat.testBit_mod_two_pow, Nat.testBit_two_pow]
  by_cases e : j = i
  · subst j
    simp [hi]
  · by_cases hj : j < i
    · simp [before j hj, Ne.symm e]
    · have h : ¬j < i+1 := by omega
      simp [h, Ne.symm e]

def lowBit (p : Nat) : Nat := p ^^^ (p &&& (p - 1))

theorem lowBit_eq {p i : Nat}
    (hi : p.testBit i = true) (before : ∀ j < i, p.testBit j = false) :
    lowBit p = 2^i := by
  have hrem := lowRemainder hi before
  let base := 2^(i+1)
  let q := p / base
  have hp : p = base*q + 2^i := by
    have h := Nat.mod_add_div p base
    change p % (2^(i+1)) + base*q = p at h
    rw [hrem, Nat.add_comm] at h
    exact h.symm
  have hprev : p-1 = base*q + (2^i-1) := by
    have pos := Nat.two_pow_pos i
    omega
  have hpos : 2^i < base := by
    dsimp [base]
    rw [Nat.pow_succ]
    have pos := Nat.two_pow_pos i
    omega
  have hsmall : 2^i-1 < base := by omega
  apply Nat.eq_of_testBit_eq
  intro j
  unfold lowBit
  rw [Nat.testBit_xor, Nat.testBit_and]
  have hbit : p.testBit j =
      if j < i+1 then (2^i : Nat).testBit j else q.testBit (j-(i+1)) := by
    rw [hp]
    exact Nat.testBit_two_pow_mul_add q hpos j
  have hbitprev : (p-1).testBit j =
      if j < i+1 then (2^i-1 : Nat).testBit j else q.testBit (j-(i+1)) := by
    rw [hprev]
    exact Nat.testBit_two_pow_mul_add q hsmall j
  rw [hbit, hbitprev, Nat.testBit_two_pow_sub_one, Nat.testBit_two_pow]
  by_cases hj : j < i+1
  · simp [hj]
    by_cases he : j = i
    · subst j
      simp
    · simp [Ne.symm he]
  · have hn : i ≠ j := by omega
    simp [hj, hn]

def pickViaLowBit (depth p : Nat) : Nat :=
  if p < 2^(2^depth) then (lowBit p).log2 else p.log2

theorem pickViaLowBit_eq (d p : Nat) (h : p ≠ 0) : pickViaLowBit d p = pick d p := by
  by_cases hb : p < 2^(2^d)
  · obtain ⟨hit, before⟩ := pick_first h hb
    unfold pickViaLowBit
    rw [ite_eq_left hb, lowBit_eq hit before, Nat.log2_two_pow]
  · simp [pickViaLowBit,pick,hb]

end BinaryDeletion.FrozenFast
