import FrozenBD01DegreesJoin0x3498

namespace BinaryDeletion.Frozen.BD01

set_option maxRecDepth 130000
set_option maxHeartbeats 0

theorem frozenDegrees (i : Nat) (h : i < 3498) :
    FrozenGraphCertificate.checkDegree rowAtRank degreeAtRank 3498 i = true :=
  checkedDegreeOfOK (degreeChecked0x3498 i (Nat.zero_le i) h)
#print axioms frozenDegrees

end BinaryDeletion.Frozen.BD01
