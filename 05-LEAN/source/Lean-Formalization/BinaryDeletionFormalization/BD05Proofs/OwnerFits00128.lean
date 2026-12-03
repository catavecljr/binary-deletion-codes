module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice00128 : BD01.scan ownerFits 32 128 = true := by decide +kernel
private theorem slice00160 : BD01.scan ownerFits 32 160 = true := by decide +kernel
private theorem slice00192 : BD01.scan ownerFits 32 192 = true := by decide +kernel
private theorem slice00224 : BD01.scan ownerFits 32 224 = true := by decide +kernel

theorem checkOwnerFits00128 : BD01.scan ownerFits 128 128 = true :=
  (@BD01.combine ownerFits 64 64 128 (@BD01.combine ownerFits 32 32 128 slice00128 slice00160) (@BD01.combine ownerFits 32 32 192 slice00192 slice00224))

end BinaryDeletion.BD05
