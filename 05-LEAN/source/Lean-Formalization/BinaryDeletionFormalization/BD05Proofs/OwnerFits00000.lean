module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice00000 : BD01.scan ownerFits 32 0 = true := by decide +kernel
private theorem slice00032 : BD01.scan ownerFits 32 32 = true := by decide +kernel
private theorem slice00064 : BD01.scan ownerFits 32 64 = true := by decide +kernel
private theorem slice00096 : BD01.scan ownerFits 32 96 = true := by decide +kernel

theorem checkOwnerFits00000 : BD01.scan ownerFits 128 0 = true :=
  (@BD01.combine ownerFits 64 64 0 (@BD01.combine ownerFits 32 32 0 slice00000 slice00032) (@BD01.combine ownerFits 32 32 64 slice00064 slice00096))

end BinaryDeletion.BD05
