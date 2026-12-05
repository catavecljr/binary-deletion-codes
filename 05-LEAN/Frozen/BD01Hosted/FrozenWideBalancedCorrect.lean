import FrozenWide
import FrozenWideBalanced

namespace BinaryDeletion.FrozenWideBalanced

private theorem firstWithin_eq (depth p : Nat) :
    firstWithin depth p = FrozenFast.firstWithin depth p := by
  induction depth generalizing p with
  | zero => rfl
  | succ depth ih =>
    simp only [firstWithin, FrozenFast.firstWithin, ih]

private theorem pick_eq (depth p : Nat) (hp : p ≠ 0) :
    pick depth p = FrozenWide.pick depth p := by
  by_cases hb : p < 2 ^ (2 ^ depth)
  · have he : firstWithin depth p = FrozenFast.pick depth p := by
      simp only [FrozenFast.pick, hb, ite_true, firstWithin_eq]
    obtain ⟨hit, before⟩ := FrozenFast.pick_first hp hb
    simp only [pick, hb, ite_true, he, FrozenWide.pick,
      FrozenFast.lowBit_eq hit before, Nat.log2_two_pow]
  · simp only [pick, hb, ite_false]
    rfl
theorem small_eq (depth : Nat) (k p : Nat) :
    small depth k p = FrozenWide.small depth k p := by
  induction k generalizing p with
  | zero => rfl
  | succ k ih =>
    by_cases hp : p = 0
    · simp [small, FrozenWide.small, hp]
    · simp only [small, FrozenWide.small, hp, ite_false, diff, CliqueSearch.diff, single,
        CliqueSearch.single, pick_eq depth p hp, ih]

private theorem layer_eq (row : Nat → Nat) (depth fuel p : Nat) :
    layer row depth fuel p = FrozenWide.layer row depth fuel p := by
  induction fuel generalizing p with
  | zero => rfl
  | succ fuel ih =>
    by_cases hp : p = 0
    · simp [layer, FrozenWide.layer, hp]
    · simp only [layer, FrozenWide.layer, hp, ite_false, diff, CliqueSearch.diff, single,
        CliqueSearch.single, pick_eq depth p hp, ih]

theorem uncovered_eq (row : Nat → Nat) (depth size fuel p : Nat) :
    uncovered row depth size fuel p = FrozenWide.uncovered row depth size fuel p := by
  induction fuel generalizing p with
  | zero => rfl
  | succ fuel ih =>
    simp only [uncovered, FrozenWide.uncovered, layer_eq, diff, CliqueSearch.diff, ih]

theorem schedule_eq (row : Nat → Nat) (depth size fuel p : Nat) (acc : List Nat) :
    schedule row depth size fuel p acc = FrozenWide.schedule row depth size fuel p acc := by
  induction fuel generalizing p acc with
  | zero => rfl
  | succ fuel ih =>
    simp only [schedule, FrozenWide.schedule, layer_eq, diff, CliqueSearch.diff, ih]

private theorem visits_eq (row : Nat → Nat) (child : Nat → Nat → Option Nat)
    (todo : Nat) (vs : List Nat) (p pos : Nat) :
    visits row child todo vs p pos = FrozenWide.visits row child todo vs p pos := by
  induction vs generalizing p pos with
  | nil => rfl
  | cons v vs ih =>
    simp only [visits, FrozenWide.visits, diff, CliqueSearch.diff, single, CliqueSearch.single, ih]

theorem node_eq (row : Nat → Nat) (depth size : Nat) (tagAt : Nat → Option UInt8) :
    node row depth size tagAt = FrozenWide.node row depth size tagAt := by
  funext k
  induction k with
  | zero => rfl
  | succ k ih =>
    funext p pos
    simp only [node, FrozenWide.node, small_eq, uncovered_eq, schedule_eq, ih, visits_eq]

#print axioms node_eq

end BinaryDeletion.FrozenWideBalanced
