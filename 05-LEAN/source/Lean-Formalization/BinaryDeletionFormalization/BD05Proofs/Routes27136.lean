module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece27136 : BD01.scan routes 32 27136 = true := by decide +kernel
private theorem piece27168 : BD01.scan routes 32 27168 = true := by decide +kernel
private theorem piece27200 : BD01.scan routes 32 27200 = true := by decide +kernel
private theorem piece27232 : BD01.scan routes 32 27232 = true := by decide +kernel
private theorem piece27264 : BD01.scan routes 32 27264 = true := by decide +kernel
private theorem piece27296 : BD01.scan routes 32 27296 = true := by decide +kernel
private theorem piece27328 : BD01.scan routes 32 27328 = true := by decide +kernel
private theorem piece27360 : BD01.scan routes 32 27360 = true := by decide +kernel

theorem checkRoutes27136 : BD01.scan routes 256 27136 = true :=
  (@BD01.combine routes 128 128 27136 (@BD01.combine routes 64 64 27136 (@BD01.combine routes 32 32 27136 piece27136 piece27168) (@BD01.combine routes 32 32 27200 piece27200 piece27232)) (@BD01.combine routes 64 64 27264 (@BD01.combine routes 32 32 27264 piece27264 piece27296) (@BD01.combine routes 32 32 27328 piece27328 piece27360)))

end BinaryDeletion.BD05
