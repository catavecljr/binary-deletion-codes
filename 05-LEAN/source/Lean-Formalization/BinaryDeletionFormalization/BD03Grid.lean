module

public import BinaryDeletionFormalization.BD03Data
public import BinaryDeletionFormalization.OwnerTranspose

@[expose] public section
namespace BinaryDeletion.BD03

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

open Residual

def tile (i : Nat) : Bool := blockOK model (i / 8) (i % 8)

def ownerFits (i : Nat) : Bool := decide (model.owner i < 2 ^ 8192)

end BinaryDeletion.BD03
