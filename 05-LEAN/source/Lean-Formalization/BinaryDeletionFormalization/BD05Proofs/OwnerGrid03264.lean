module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice03264 : BD01.scan tile 8 3264 = true := by decide +kernel
private theorem slice03272 : BD01.scan tile 8 3272 = true := by decide +kernel
private theorem slice03280 : BD01.scan tile 8 3280 = true := by decide +kernel
private theorem slice03288 : BD01.scan tile 8 3288 = true := by decide +kernel
private theorem slice03296 : BD01.scan tile 8 3296 = true := by decide +kernel
private theorem slice03304 : BD01.scan tile 8 3304 = true := by decide +kernel
private theorem slice03312 : BD01.scan tile 8 3312 = true := by decide +kernel
private theorem slice03320 : BD01.scan tile 8 3320 = true := by decide +kernel

theorem checkOwnerGrid03264 : BD01.scan tile 64 3264 = true :=
  (@BD01.combine tile 32 32 3264 (@BD01.combine tile 16 16 3264 (@BD01.combine tile 8 8 3264 slice03264 slice03272) (@BD01.combine tile 8 8 3280 slice03280 slice03288)) (@BD01.combine tile 16 16 3296 (@BD01.combine tile 8 8 3296 slice03296 slice03304) (@BD01.combine tile 8 8 3312 slice03312 slice03320)))

end BinaryDeletion.BD05
