module

public import BinaryDeletionFormalization.ResidualCertificate
public import BinaryDeletionFormalization.BD01Data
public import BinaryDeletionFormalization.BD03DataBalls
public import BinaryDeletionFormalization.BD03DataOwners
public import BinaryDeletionFormalization.BD03DataRanks

@[expose] public section
namespace BinaryDeletion.BD03

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

open Residual

def model : Model where
  depth := 13
  size := 4548
  balls := dataBalls
  rank := dataRanks.get
  owner := dataOwners.get

def routes : Nat → Bool := routeOK model 13 4
def owners : Nat → Bool := ownerOK model

end BinaryDeletion.BD03
