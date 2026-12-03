module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice00384 : BD01.scan ownerFits 32 384 = true := by decide +kernel
private theorem slice00416 : BD01.scan ownerFits 32 416 = true := by decide +kernel
private theorem slice00448 : BD01.scan ownerFits 32 448 = true := by decide +kernel
private theorem slice00480 : BD01.scan ownerFits 32 480 = true := by decide +kernel

theorem checkOwnerFits00384 : BD01.scan ownerFits 128 384 = true :=
  (@BD01.combine ownerFits 64 64 384 (@BD01.combine ownerFits 32 32 384 slice00384 slice00416) (@BD01.combine ownerFits 32 32 448 slice00448 slice00480))

end BinaryDeletion.BD05
