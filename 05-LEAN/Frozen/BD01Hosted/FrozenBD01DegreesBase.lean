import FrozenBD01GraphInputs
import BinaryDeletionFormalization.FrozenCoverage
import FrozenFastDegree

namespace BinaryDeletion.Frozen.BD01

set_option maxRecDepth 130000
set_option maxHeartbeats 0

open BinaryDeletion.Frozen.Coverage

def degreeCountOK (i : Nat) : Bool :=
  decide (BinaryDeletion.FrozenFastDegree.count 3498 (rowAtRank i) = degreeAtRank i)

theorem checkedDegreeOfOK {i : Nat} (h : degreeCountOK i = true) :
    FrozenGraphCertificate.checkDegree rowAtRank degreeAtRank 3498 i = true :=
  BinaryDeletion.FrozenFastDegree.degree_checked (of_decide_eq_true h)

end BinaryDeletion.Frozen.BD01
