module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece00000 : BD01.scan routes 32 0 = true := by decide +kernel
private theorem piece00032 : BD01.scan routes 32 32 = true := by decide +kernel
private theorem piece00064 : BD01.scan routes 32 64 = true := by decide +kernel
private theorem piece00096 : BD01.scan routes 32 96 = true := by decide +kernel
private theorem piece00128 : BD01.scan routes 32 128 = true := by decide +kernel
private theorem piece00160 : BD01.scan routes 32 160 = true := by decide +kernel
private theorem piece00192 : BD01.scan routes 32 192 = true := by decide +kernel
private theorem piece00224 : BD01.scan routes 32 224 = true := by decide +kernel

theorem checkRoutes00000 : BD01.scan routes 256 0 = true :=
  (@BD01.combine routes 128 128 0 (@BD01.combine routes 64 64 0 (@BD01.combine routes 32 32 0 piece00000 piece00032) (@BD01.combine routes 32 32 64 piece00064 piece00096)) (@BD01.combine routes 64 64 128 (@BD01.combine routes 32 32 128 piece00128 piece00160) (@BD01.combine routes 32 32 192 piece00192 piece00224)))

end BinaryDeletion.BD05
