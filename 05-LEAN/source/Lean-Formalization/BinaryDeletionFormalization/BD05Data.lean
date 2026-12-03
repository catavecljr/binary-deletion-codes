module

public import BinaryDeletionFormalization.ResidualCertificate
public import BinaryDeletionFormalization.BD01Data
public import BinaryDeletionFormalization.BD05DataBalls
public import BinaryDeletionFormalization.BD05DataOwners
public import BinaryDeletionFormalization.BD05DataRanks

@[expose] public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

open Residual

def model : Model where
  depth := 15
  size := 16692
  balls := dataBalls
  rank := dataRanks.get
  owner := dataOwners.get

def routes : Nat → Bool := routeOK model 15 5
def owners : Nat → Bool := ownerOK model

end BinaryDeletion.BD05
