module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece03072 : BD01.scan routes 32 3072 = true := by decide +kernel
private theorem piece03104 : BD01.scan routes 32 3104 = true := by decide +kernel
private theorem piece03136 : BD01.scan routes 32 3136 = true := by decide +kernel
private theorem piece03168 : BD01.scan routes 32 3168 = true := by decide +kernel
private theorem piece03200 : BD01.scan routes 32 3200 = true := by decide +kernel
private theorem piece03232 : BD01.scan routes 32 3232 = true := by decide +kernel
private theorem piece03264 : BD01.scan routes 32 3264 = true := by decide +kernel
private theorem piece03296 : BD01.scan routes 32 3296 = true := by decide +kernel

theorem checkRoutes03072 : BD01.scan routes 256 3072 = true :=
  (@BD01.combine routes 128 128 3072 (@BD01.combine routes 64 64 3072 (@BD01.combine routes 32 32 3072 piece03072 piece03104) (@BD01.combine routes 32 32 3136 piece03136 piece03168)) (@BD01.combine routes 64 64 3200 (@BD01.combine routes 32 32 3200 piece03200 piece03232) (@BD01.combine routes 32 32 3264 piece03264 piece03296)))

end BinaryDeletion.BD05
