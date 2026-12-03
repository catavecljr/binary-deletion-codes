module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice04032 : BD01.scan tile 8 4032 = true := by decide +kernel
private theorem slice04040 : BD01.scan tile 8 4040 = true := by decide +kernel
private theorem slice04048 : BD01.scan tile 8 4048 = true := by decide +kernel
private theorem slice04056 : BD01.scan tile 8 4056 = true := by decide +kernel
private theorem slice04064 : BD01.scan tile 8 4064 = true := by decide +kernel
private theorem slice04072 : BD01.scan tile 8 4072 = true := by decide +kernel
private theorem slice04080 : BD01.scan tile 8 4080 = true := by decide +kernel
private theorem slice04088 : BD01.scan tile 8 4088 = true := by decide +kernel

theorem checkOwnerGrid04032 : BD01.scan tile 64 4032 = true :=
  (@BD01.combine tile 32 32 4032 (@BD01.combine tile 16 16 4032 (@BD01.combine tile 8 8 4032 slice04032 slice04040) (@BD01.combine tile 8 8 4048 slice04048 slice04056)) (@BD01.combine tile 16 16 4064 (@BD01.combine tile 8 8 4064 slice04064 slice04072) (@BD01.combine tile 8 8 4080 slice04080 slice04088)))

end BinaryDeletion.BD05
