module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice05952 : BD01.scan tile 8 5952 = true := by decide +kernel
private theorem slice05960 : BD01.scan tile 8 5960 = true := by decide +kernel
private theorem slice05968 : BD01.scan tile 8 5968 = true := by decide +kernel
private theorem slice05976 : BD01.scan tile 8 5976 = true := by decide +kernel
private theorem slice05984 : BD01.scan tile 8 5984 = true := by decide +kernel
private theorem slice05992 : BD01.scan tile 8 5992 = true := by decide +kernel
private theorem slice06000 : BD01.scan tile 8 6000 = true := by decide +kernel
private theorem slice06008 : BD01.scan tile 8 6008 = true := by decide +kernel

theorem checkOwnerGrid05952 : BD01.scan tile 64 5952 = true :=
  (@BD01.combine tile 32 32 5952 (@BD01.combine tile 16 16 5952 (@BD01.combine tile 8 8 5952 slice05952 slice05960) (@BD01.combine tile 8 8 5968 slice05968 slice05976)) (@BD01.combine tile 16 16 5984 (@BD01.combine tile 8 8 5984 slice05984 slice05992) (@BD01.combine tile 8 8 6000 slice06000 slice06008)))

end BinaryDeletion.BD05
