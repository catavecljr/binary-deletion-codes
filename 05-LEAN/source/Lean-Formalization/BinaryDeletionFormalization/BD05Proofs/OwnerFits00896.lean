module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice00896 : BD01.scan ownerFits 32 896 = true := by decide +kernel
private theorem slice00928 : BD01.scan ownerFits 32 928 = true := by decide +kernel
private theorem slice00960 : BD01.scan ownerFits 32 960 = true := by decide +kernel
private theorem slice00992 : BD01.scan ownerFits 32 992 = true := by decide +kernel

theorem checkOwnerFits00896 : BD01.scan ownerFits 128 896 = true :=
  (@BD01.combine ownerFits 64 64 896 (@BD01.combine ownerFits 32 32 896 slice00896 slice00928) (@BD01.combine ownerFits 32 32 960 slice00960 slice00992))

end BinaryDeletion.BD05
