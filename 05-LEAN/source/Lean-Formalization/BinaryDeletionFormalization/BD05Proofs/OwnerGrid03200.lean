module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice03200 : BD01.scan tile 8 3200 = true := by decide +kernel
private theorem slice03208 : BD01.scan tile 8 3208 = true := by decide +kernel
private theorem slice03216 : BD01.scan tile 8 3216 = true := by decide +kernel
private theorem slice03224 : BD01.scan tile 8 3224 = true := by decide +kernel
private theorem slice03232 : BD01.scan tile 8 3232 = true := by decide +kernel
private theorem slice03240 : BD01.scan tile 8 3240 = true := by decide +kernel
private theorem slice03248 : BD01.scan tile 8 3248 = true := by decide +kernel
private theorem slice03256 : BD01.scan tile 8 3256 = true := by decide +kernel

theorem checkOwnerGrid03200 : BD01.scan tile 64 3200 = true :=
  (@BD01.combine tile 32 32 3200 (@BD01.combine tile 16 16 3200 (@BD01.combine tile 8 8 3200 slice03200 slice03208) (@BD01.combine tile 8 8 3216 slice03216 slice03224)) (@BD01.combine tile 16 16 3232 (@BD01.combine tile 8 8 3232 slice03232 slice03240) (@BD01.combine tile 8 8 3248 slice03248 slice03256)))

end BinaryDeletion.BD05
