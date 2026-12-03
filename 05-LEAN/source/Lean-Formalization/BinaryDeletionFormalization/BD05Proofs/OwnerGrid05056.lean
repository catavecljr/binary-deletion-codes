module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice05056 : BD01.scan tile 8 5056 = true := by decide +kernel
private theorem slice05064 : BD01.scan tile 8 5064 = true := by decide +kernel
private theorem slice05072 : BD01.scan tile 8 5072 = true := by decide +kernel
private theorem slice05080 : BD01.scan tile 8 5080 = true := by decide +kernel
private theorem slice05088 : BD01.scan tile 8 5088 = true := by decide +kernel
private theorem slice05096 : BD01.scan tile 8 5096 = true := by decide +kernel
private theorem slice05104 : BD01.scan tile 8 5104 = true := by decide +kernel
private theorem slice05112 : BD01.scan tile 8 5112 = true := by decide +kernel

theorem checkOwnerGrid05056 : BD01.scan tile 64 5056 = true :=
  (@BD01.combine tile 32 32 5056 (@BD01.combine tile 16 16 5056 (@BD01.combine tile 8 8 5056 slice05056 slice05064) (@BD01.combine tile 8 8 5072 slice05072 slice05080)) (@BD01.combine tile 16 16 5088 (@BD01.combine tile 8 8 5088 slice05088 slice05096) (@BD01.combine tile 8 8 5104 slice05104 slice05112)))

end BinaryDeletion.BD05
