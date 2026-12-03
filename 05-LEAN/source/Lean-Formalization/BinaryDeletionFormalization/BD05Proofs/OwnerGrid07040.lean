module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice07040 : BD01.scan tile 8 7040 = true := by decide +kernel
private theorem slice07048 : BD01.scan tile 8 7048 = true := by decide +kernel
private theorem slice07056 : BD01.scan tile 8 7056 = true := by decide +kernel
private theorem slice07064 : BD01.scan tile 8 7064 = true := by decide +kernel
private theorem slice07072 : BD01.scan tile 8 7072 = true := by decide +kernel
private theorem slice07080 : BD01.scan tile 8 7080 = true := by decide +kernel
private theorem slice07088 : BD01.scan tile 8 7088 = true := by decide +kernel
private theorem slice07096 : BD01.scan tile 8 7096 = true := by decide +kernel

theorem checkOwnerGrid07040 : BD01.scan tile 64 7040 = true :=
  (@BD01.combine tile 32 32 7040 (@BD01.combine tile 16 16 7040 (@BD01.combine tile 8 8 7040 slice07040 slice07048) (@BD01.combine tile 8 8 7056 slice07056 slice07064)) (@BD01.combine tile 16 16 7072 (@BD01.combine tile 8 8 7072 slice07072 slice07080) (@BD01.combine tile 8 8 7088 slice07088 slice07096)))

end BinaryDeletion.BD05
