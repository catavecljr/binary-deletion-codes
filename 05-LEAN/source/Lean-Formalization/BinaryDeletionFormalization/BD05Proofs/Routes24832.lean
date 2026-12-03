module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece24832 : BD01.scan routes 32 24832 = true := by decide +kernel
private theorem piece24864 : BD01.scan routes 32 24864 = true := by decide +kernel
private theorem piece24896 : BD01.scan routes 32 24896 = true := by decide +kernel
private theorem piece24928 : BD01.scan routes 32 24928 = true := by decide +kernel
private theorem piece24960 : BD01.scan routes 32 24960 = true := by decide +kernel
private theorem piece24992 : BD01.scan routes 32 24992 = true := by decide +kernel
private theorem piece25024 : BD01.scan routes 32 25024 = true := by decide +kernel
private theorem piece25056 : BD01.scan routes 32 25056 = true := by decide +kernel

theorem checkRoutes24832 : BD01.scan routes 256 24832 = true :=
  (@BD01.combine routes 128 128 24832 (@BD01.combine routes 64 64 24832 (@BD01.combine routes 32 32 24832 piece24832 piece24864) (@BD01.combine routes 32 32 24896 piece24896 piece24928)) (@BD01.combine routes 64 64 24960 (@BD01.combine routes 32 32 24960 piece24960 piece24992) (@BD01.combine routes 32 32 25024 piece25024 piece25056)))

end BinaryDeletion.BD05
