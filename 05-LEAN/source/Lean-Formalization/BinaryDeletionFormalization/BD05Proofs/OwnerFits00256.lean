module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice00256 : BD01.scan ownerFits 32 256 = true := by decide +kernel
private theorem slice00288 : BD01.scan ownerFits 32 288 = true := by decide +kernel
private theorem slice00320 : BD01.scan ownerFits 32 320 = true := by decide +kernel
private theorem slice00352 : BD01.scan ownerFits 32 352 = true := by decide +kernel

theorem checkOwnerFits00256 : BD01.scan ownerFits 128 256 = true :=
  (@BD01.combine ownerFits 64 64 256 (@BD01.combine ownerFits 32 32 256 slice00256 slice00288) (@BD01.combine ownerFits 32 32 320 slice00320 slice00352))

end BinaryDeletion.BD05
