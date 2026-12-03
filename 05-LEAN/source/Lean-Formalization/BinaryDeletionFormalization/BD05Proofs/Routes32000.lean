module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece32000 : BD01.scan routes 32 32000 = true := by decide +kernel
private theorem piece32032 : BD01.scan routes 32 32032 = true := by decide +kernel
private theorem piece32064 : BD01.scan routes 32 32064 = true := by decide +kernel
private theorem piece32096 : BD01.scan routes 32 32096 = true := by decide +kernel
private theorem piece32128 : BD01.scan routes 32 32128 = true := by decide +kernel
private theorem piece32160 : BD01.scan routes 32 32160 = true := by decide +kernel
private theorem piece32192 : BD01.scan routes 32 32192 = true := by decide +kernel
private theorem piece32224 : BD01.scan routes 32 32224 = true := by decide +kernel

theorem checkRoutes32000 : BD01.scan routes 256 32000 = true :=
  (@BD01.combine routes 128 128 32000 (@BD01.combine routes 64 64 32000 (@BD01.combine routes 32 32 32000 piece32000 piece32032) (@BD01.combine routes 32 32 32064 piece32064 piece32096)) (@BD01.combine routes 64 64 32128 (@BD01.combine routes 32 32 32128 piece32128 piece32160) (@BD01.combine routes 32 32 32192 piece32192 piece32224)))

end BinaryDeletion.BD05
