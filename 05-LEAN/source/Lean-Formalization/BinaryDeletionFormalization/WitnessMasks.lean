module

public import BinaryDeletionFormalization.BallDP

@[expose] public section

namespace BinaryDeletion

open CliqueSearch

def fastWordMask {n : Nat} (t : Nat) (w : Word n) : Nat :=
  BD01.rowAt (BD01.ballRow (List.ofFn w)) (n - t)

theorem fastWordMask_eq {n t : Nat} (w : Word n) : fastWordMask t w = wordBallMask n t w :=
  BD01.ballRow_spec _ _

theorem disjoint_of_fast_masks {n t : Nat} {u v : Word n}
    (h : fastWordMask t u &&& fastWordMask t v = 0) :
    Disjoint (deletionBall n t u) (deletionBall n t v) := by
  rw [fastWordMask_eq, fastWordMask_eq] at h
  apply Finset.disjoint_left.mpr
  intro ys hu hv
  have hleft := (ballMask_spec (List.ofFn u) (n - t) (binIndex ys)).mpr ⟨ys, hu, rfl⟩
  have hright := (ballMask_spec (List.ofFn v) (n - t) (binIndex ys)).mpr ⟨ys, hv, rfl⟩
  have hbit := has_cap.mpr ⟨hleft, hright⟩
  change Has (wordBallMask n t u &&& wordBallMask n t v) (binIndex ys) at hbit
  rw [h] at hbit
  simp [Has] at hbit

end BinaryDeletion
