module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece28416 : BD01.scan routes 32 28416 = true := by decide +kernel
private theorem piece28448 : BD01.scan routes 32 28448 = true := by decide +kernel
private theorem piece28480 : BD01.scan routes 32 28480 = true := by decide +kernel
private theorem piece28512 : BD01.scan routes 32 28512 = true := by decide +kernel
private theorem piece28544 : BD01.scan routes 32 28544 = true := by decide +kernel
private theorem piece28576 : BD01.scan routes 32 28576 = true := by decide +kernel
private theorem piece28608 : BD01.scan routes 32 28608 = true := by decide +kernel
private theorem piece28640 : BD01.scan routes 32 28640 = true := by decide +kernel

theorem checkRoutes28416 : BD01.scan routes 256 28416 = true :=
  (@BD01.combine routes 128 128 28416 (@BD01.combine routes 64 64 28416 (@BD01.combine routes 32 32 28416 piece28416 piece28448) (@BD01.combine routes 32 32 28480 piece28480 piece28512)) (@BD01.combine routes 64 64 28544 (@BD01.combine routes 32 32 28544 piece28544 piece28576) (@BD01.combine routes 32 32 28608 piece28608 piece28640)))

end BinaryDeletion.BD05
