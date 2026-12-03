module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice00640 : BD01.scan ownerFits 32 640 = true := by decide +kernel
private theorem slice00672 : BD01.scan ownerFits 32 672 = true := by decide +kernel
private theorem slice00704 : BD01.scan ownerFits 32 704 = true := by decide +kernel
private theorem slice00736 : BD01.scan ownerFits 32 736 = true := by decide +kernel

theorem checkOwnerFits00640 : BD01.scan ownerFits 128 640 = true :=
  (@BD01.combine ownerFits 64 64 640 (@BD01.combine ownerFits 32 32 640 slice00640 slice00672) (@BD01.combine ownerFits 32 32 704 slice00704 slice00736))

end BinaryDeletion.BD05
