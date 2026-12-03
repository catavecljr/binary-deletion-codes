module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice02368 : BD01.scan tile 8 2368 = true := by decide +kernel
private theorem slice02376 : BD01.scan tile 8 2376 = true := by decide +kernel
private theorem slice02384 : BD01.scan tile 8 2384 = true := by decide +kernel
private theorem slice02392 : BD01.scan tile 8 2392 = true := by decide +kernel
private theorem slice02400 : BD01.scan tile 8 2400 = true := by decide +kernel
private theorem slice02408 : BD01.scan tile 8 2408 = true := by decide +kernel
private theorem slice02416 : BD01.scan tile 8 2416 = true := by decide +kernel
private theorem slice02424 : BD01.scan tile 8 2424 = true := by decide +kernel

theorem checkOwnerGrid02368 : BD01.scan tile 64 2368 = true :=
  (@BD01.combine tile 32 32 2368 (@BD01.combine tile 16 16 2368 (@BD01.combine tile 8 8 2368 slice02368 slice02376) (@BD01.combine tile 8 8 2384 slice02384 slice02392)) (@BD01.combine tile 16 16 2400 (@BD01.combine tile 8 8 2400 slice02400 slice02408) (@BD01.combine tile 8 8 2416 slice02416 slice02424)))

end BinaryDeletion.BD05
