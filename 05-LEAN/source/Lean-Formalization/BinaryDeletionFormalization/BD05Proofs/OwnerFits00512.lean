module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice00512 : BD01.scan ownerFits 32 512 = true := by decide +kernel
private theorem slice00544 : BD01.scan ownerFits 32 544 = true := by decide +kernel
private theorem slice00576 : BD01.scan ownerFits 32 576 = true := by decide +kernel
private theorem slice00608 : BD01.scan ownerFits 32 608 = true := by decide +kernel

theorem checkOwnerFits00512 : BD01.scan ownerFits 128 512 = true :=
  (@BD01.combine ownerFits 64 64 512 (@BD01.combine ownerFits 32 32 512 slice00512 slice00544) (@BD01.combine ownerFits 32 32 576 slice00576 slice00608))

end BinaryDeletion.BD05
