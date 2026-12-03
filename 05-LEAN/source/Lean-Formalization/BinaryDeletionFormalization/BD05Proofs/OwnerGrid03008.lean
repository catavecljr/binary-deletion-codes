module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice03008 : BD01.scan tile 8 3008 = true := by decide +kernel
private theorem slice03016 : BD01.scan tile 8 3016 = true := by decide +kernel
private theorem slice03024 : BD01.scan tile 8 3024 = true := by decide +kernel
private theorem slice03032 : BD01.scan tile 8 3032 = true := by decide +kernel
private theorem slice03040 : BD01.scan tile 8 3040 = true := by decide +kernel
private theorem slice03048 : BD01.scan tile 8 3048 = true := by decide +kernel
private theorem slice03056 : BD01.scan tile 8 3056 = true := by decide +kernel
private theorem slice03064 : BD01.scan tile 8 3064 = true := by decide +kernel

theorem checkOwnerGrid03008 : BD01.scan tile 64 3008 = true :=
  (@BD01.combine tile 32 32 3008 (@BD01.combine tile 16 16 3008 (@BD01.combine tile 8 8 3008 slice03008 slice03016) (@BD01.combine tile 8 8 3024 slice03024 slice03032)) (@BD01.combine tile 16 16 3040 (@BD01.combine tile 8 8 3040 slice03040 slice03048) (@BD01.combine tile 8 8 3056 slice03056 slice03064)))

end BinaryDeletion.BD05
