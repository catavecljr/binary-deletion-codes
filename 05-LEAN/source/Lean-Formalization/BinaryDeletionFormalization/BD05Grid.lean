module

public import BinaryDeletionFormalization.BD05Data
public import BinaryDeletionFormalization.OwnerTranspose

@[expose] public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

open Residual

def tile (i : Nat) : Bool := blockOK model (i / 16) (i % 16)

def ownerFits (i : Nat) : Bool := decide (model.owner i < 2 ^ 32768)

end BinaryDeletion.BD05
