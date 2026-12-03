module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice01024 : BD01.scan tile 8 1024 = true := by decide +kernel
private theorem slice01032 : BD01.scan tile 8 1032 = true := by decide +kernel
private theorem slice01040 : BD01.scan tile 8 1040 = true := by decide +kernel
private theorem slice01048 : BD01.scan tile 8 1048 = true := by decide +kernel
private theorem slice01056 : BD01.scan tile 8 1056 = true := by decide +kernel
private theorem slice01064 : BD01.scan tile 8 1064 = true := by decide +kernel
private theorem slice01072 : BD01.scan tile 8 1072 = true := by decide +kernel
private theorem slice01080 : BD01.scan tile 8 1080 = true := by decide +kernel

theorem checkOwnerGrid01024 : BD01.scan tile 64 1024 = true :=
  (@BD01.combine tile 32 32 1024 (@BD01.combine tile 16 16 1024 (@BD01.combine tile 8 8 1024 slice01024 slice01032) (@BD01.combine tile 8 8 1040 slice01040 slice01048)) (@BD01.combine tile 16 16 1056 (@BD01.combine tile 8 8 1056 slice01056 slice01064) (@BD01.combine tile 8 8 1072 slice01072 slice01080)))

end BinaryDeletion.BD05
