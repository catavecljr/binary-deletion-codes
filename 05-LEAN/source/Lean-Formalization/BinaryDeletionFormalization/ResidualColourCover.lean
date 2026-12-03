module

public import BinaryDeletionFormalization.ResidualCertificate

@[expose] public section

namespace BinaryDeletion.Residual

open CliqueSearch
open BD01 (Colour verticesMask has_verticesMask)

/-- The listed owners cover every vertex that shares one of the specified outputs. -/
def outputOwners (m : Model) : List Nat → Nat
  | [] => 0
  | o :: os => m.owner o ||| outputOwners m os

private theorem has_outputOwners (m : Model) (os : List Nat) (i : Nat) :
    Has (outputOwners m os) i ↔ ∃ o ∈ os, Has (m.owner o) i := by
  induction os with
  | nil => simp [outputOwners, Has]
  | cons o os ih => simp only [outputOwners, has_cup, ih, List.mem_cons, exists_eq_or_imp]

private theorem blockers_contains (owner : Nat → Nat) (depth offset b i j : Nat)
    (hj : j < 2 ^ depth) (hb : Has b j) (hi : Has (owner (offset + j)) i) :
    Has (blockers owner depth offset b) i := by
  induction depth generalizing offset b j with
  | zero =>
    have h0 : j = 0 := by simpa using hj
    subst j
    simpa [blockers, Has, hb] using hi
  | succ depth ih =>
    have hn : b ≠ 0 := by intro he; simp [he, Has] at hb
    rw [blockers, ite_eq_right hn, has_cup]
    by_cases h : j < 2 ^ depth
    · exact Or.inl (ih _ _ _ h (has_cap.mpr ⟨hb, (has_below _ _).mpr h⟩) hi)
    · have hle : 2 ^ depth ≤ j := Nat.le_of_not_gt h
      have hsmall : j - 2 ^ depth < 2 ^ depth := by
        rw [Nat.pow_succ, Nat.mul_two] at hj
        omega
      have hidx : 2 ^ depth + (j - 2 ^ depth) = j := by omega
      apply Or.inr (ih _ _ _ hsmall ?_ ?_)
      · simpa [Has, Nat.testBit_shiftRight, Nat.add_comm (j - 2 ^ depth), hidx] using hb
      · simpa only [Nat.add_assoc, hidx] using hi

private theorem diff_eq_zero_of_subset (p q : Nat) (h : ∀ i, Has p i → Has q i) :
    diff p q = 0 := by
  apply Nat.eq_of_testBit_eq
  intro i
  rw [Nat.zero_testBit]
  apply Bool.eq_false_iff.mpr
  intro hbad
  obtain ⟨hp, hq⟩ := has_diff.mp hbad
  exact hq (h i hp)

/-- Every output used by the row must occur in the representative's ball.
The union of their owners must cover the entire colour class. -/
def coverRow (m : Model) (retained covered : Nat) (row : Nat × List Nat) : Bool :=
  row.2.all (fun o => decide (o < 2 ^ retained) && (ball m row.1).testBit o) &&
  diff covered (outputOwners m row.2) == 0

theorem explicit_colour_of_cover (m : Model) (retained covered : Nat)
    (rows : List (Nat × List Nat)) (hsize : 32 < (rows.map Prod.fst).length)
    (hmask : verticesMask (rows.map Prod.fst) = covered)
    (hrows : rows.all (coverRow m retained covered) = true) :
    colourOK m retained (.explicit (rows.map Prod.fst)) = true := by
  rw [colourOK, ite_eq_right (Nat.not_le_of_gt hsize)]
  apply List.all_eq_true.mpr
  intro v hv
  obtain ⟨row, hr, rfl⟩ := List.mem_map.mp hv
  have hrow := Bool.and_eq_true_iff.mp (List.all_eq_true.mp hrows row hr)
  apply beq_iff_eq.mpr
  rw [hmask]
  apply diff_eq_zero_of_subset
  intro i hi
  have howner : Has (outputOwners m row.2) i := by
    by_contra hn
    have hz := has_diff.mpr ⟨hi, hn⟩
    rw [beq_iff_eq.mp hrow.2] at hz
    simp [Has] at hz
  obtain ⟨o, ho, hio⟩ := (has_outputOwners m row.2 i).mp howner
  have ⟨hRange, hBit⟩ := Bool.and_eq_true_iff.mp (List.all_eq_true.mp hrow.1 o ho)
  exact blockers_contains _ _ _ _ _ _ (of_decide_eq_true hRange) hBit (by simpa only [Nat.zero_add] using hio)

/-- A colour may be given in the original format or accompanied by a cover
of the class whose rows each need only a few deletion outputs. -/
inductive CoverColour where
  | ordinary (colour : Colour)
  | witnessed (covered : Nat) (rows : List (Nat × List Nat))

def CoverColour.expand : CoverColour → Colour
  | .ordinary c => c
  | .witnessed _ rows => .explicit (rows.map Prod.fst)

def CoverColour.mask (m : Model) : CoverColour → Nat
  | .ordinary c => colourMask m c
  | .witnessed covered _ => covered

def CoverColour.check (m : Model) (retained : Nat) : CoverColour → Bool
  | .ordinary c => colourOK m retained c
  | .witnessed covered rows =>
    decide (32 < (rows.map Prod.fst).length) && (verticesMask (rows.map Prod.fst) == covered) &&
      rows.all (coverRow m retained covered)

theorem CoverColour.check_witnessed_flatten {m : Model} {retained covered : Nat}
    {parts : List (List (Nat × List Nat))} (hsize : 32 < (parts.flatten.map Prod.fst).length)
    (hmask : verticesMask (parts.flatten.map Prod.fst) = covered)
    (hrows : parts.all (fun part => part.all (coverRow m retained covered)) = true) :
    CoverColour.check m retained (.witnessed covered parts.flatten) = true := by
  exact Bool.and_eq_true_iff.mpr
    ⟨Bool.and_eq_true_iff.mpr ⟨decide_eq_true hsize, beq_iff_eq.mpr hmask⟩,
      List.all_flatten.trans hrows⟩

theorem CoverColour.sound {m : Model} {retained : Nat} {c : CoverColour}
    (h : c.check m retained = true) :
    colourMask m c.expand = c.mask m ∧ colourOK m retained c.expand = true := by
  cases c with
  | ordinary c => exact ⟨rfl, h⟩
  | witnessed covered rows =>
    have ⟨hprefix, hrows⟩ := Bool.and_eq_true_iff.mp h
    have ⟨hsize, hmask⟩ := Bool.and_eq_true_iff.mp hprefix
    have he := beq_iff_eq.mp hmask
    exact ⟨he, explicit_colour_of_cover m retained covered rows (of_decide_eq_true hsize) he hrows⟩

def coverColoursMask (m : Model) : List CoverColour → Nat
  | [] => 0
  | c :: cs => c.mask m ||| coverColoursMask m cs

private theorem coverColours_sound (m : Model) (retained : Nat) (classes : List CoverColour)
    (h : classes.all (CoverColour.check m retained) = true) :
    coloursMask m (classes.map CoverColour.expand) = coverColoursMask m classes ∧
    (classes.map CoverColour.expand).all (colourOK m retained) = true := by
  induction classes with
  | nil => exact ⟨rfl, rfl⟩
  | cons c cs ih =>
    obtain ⟨hc, hs⟩ := Bool.and_eq_true_iff.mp h
    obtain ⟨he, hv⟩ := CoverColour.sound hc
    obtain ⟨he', hv'⟩ := ih hs
    simp only [List.map_cons, coloursMask, coverColoursMask, he, he', List.all_cons,
      hv, hv', Bool.and_self]
    trivial

theorem boundFromCoveredChildren {n t : Nat} {m : Model} (hm : Valid n t m)
    {p todo k : Nat} {classes : List CoverColour} (hLength : classes.length ≤ k)
    (hValid : classes.all (CoverColour.check m (n - t)) = true)
    (hCovered : diff (diff p todo) (coverColoursMask m classes) = 0)
    {vs : List Nat} (hTodo : verticesMask vs = todo) (hBranches : Checks m (n - t) k p todo vs) :
    Bound m (k + 1) p := by
  obtain ⟨hMask, hValid'⟩ := coverColours_sound m _ classes hValid
  exact boundFromChildren hm (classes := classes.map CoverColour.expand)
    (by simpa using hLength) hValid' (by rwa [hMask]) hTodo hBranches

end BinaryDeletion.Residual
