import FrozenFast
import FrozenWide

namespace BinaryDeletion.FrozenFast
private def empty (_ : Nat) : Nat := 0
private def edge (v : Nat) : Nat := if v = 0 then 2 else 1

-- A valid tag-zero cardinality leaf and a valid branch with no children.
example : replayFile empty 2 1 #[0] 2 = some 1 := by decide +kernel
example : replayFile empty 2 2 #[1] 2 = some 1 := by decide +kernel
-- A true edge has a clique of size two, so a no-clique replay must fail.
example : replayFile edge 2 2 #[1] 2 = none := by decide +kernel
example : replayFile empty 2 1 #[1] 2 = none := by decide +kernel
example : replayFile empty 2 2 #[] 2 = none := by decide +kernel
example : replayFile empty 2 2 #[1, 1] 2 = none := by decide +kernel
example : replayFile empty 2 2 #[2] 2 = none := by decide +kernel

example : FrozenWide.replayFile empty 2 1 #[0] 2 = some 1 := by decide +kernel
example : FrozenWide.replayFile empty 2 2 #[1] 2 = some 1 := by decide +kernel
example : FrozenWide.replayFile edge 2 2 #[1] 2 = none := by decide +kernel
example : FrozenWide.replayFile empty 2 1 #[1] 2 = none := by decide +kernel
example : FrozenWide.replayFile empty 2 2 #[] 2 = none := by decide +kernel
example : FrozenWide.replayFile empty 2 2 #[1, 1] 2 = none := by decide +kernel
example : FrozenWide.replayFile empty 2 2 #[2] 2 = none := by decide +kernel

#print axioms replay_sound
#print axioms FrozenWide.replay_sound
end BinaryDeletion.FrozenFast
