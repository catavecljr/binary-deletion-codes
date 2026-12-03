module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice08000 : BD01.scan tile 8 8000 = true := by decide +kernel
private theorem slice08008 : BD01.scan tile 8 8008 = true := by decide +kernel
private theorem slice08016 : BD01.scan tile 8 8016 = true := by decide +kernel
private theorem slice08024 : BD01.scan tile 8 8024 = true := by decide +kernel
private theorem slice08032 : BD01.scan tile 8 8032 = true := by decide +kernel
private theorem slice08040 : BD01.scan tile 8 8040 = true := by decide +kernel
private theorem slice08048 : BD01.scan tile 8 8048 = true := by decide +kernel
private theorem slice08056 : BD01.scan tile 8 8056 = true := by decide +kernel

theorem checkOwnerGrid08000 : BD01.scan tile 64 8000 = true :=
  (@BD01.combine tile 32 32 8000 (@BD01.combine tile 16 16 8000 (@BD01.combine tile 8 8 8000 slice08000 slice08008) (@BD01.combine tile 8 8 8016 slice08016 slice08024)) (@BD01.combine tile 16 16 8032 (@BD01.combine tile 8 8 8032 slice08032 slice08040) (@BD01.combine tile 8 8 8048 slice08048 slice08056)))

end BinaryDeletion.BD05
