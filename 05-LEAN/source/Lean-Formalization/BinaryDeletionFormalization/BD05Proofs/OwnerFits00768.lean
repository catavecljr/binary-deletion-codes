module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice00768 : BD01.scan ownerFits 32 768 = true := by decide +kernel
private theorem slice00800 : BD01.scan ownerFits 32 800 = true := by decide +kernel
private theorem slice00832 : BD01.scan ownerFits 32 832 = true := by decide +kernel
private theorem slice00864 : BD01.scan ownerFits 32 864 = true := by decide +kernel

theorem checkOwnerFits00768 : BD01.scan ownerFits 128 768 = true :=
  (@BD01.combine ownerFits 64 64 768 (@BD01.combine ownerFits 32 32 768 slice00768 slice00800) (@BD01.combine ownerFits 32 32 832 slice00832 slice00864))

end BinaryDeletion.BD05
