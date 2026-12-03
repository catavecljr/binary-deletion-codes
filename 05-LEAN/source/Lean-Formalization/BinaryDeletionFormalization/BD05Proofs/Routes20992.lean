module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece20992 : BD01.scan routes 32 20992 = true := by decide +kernel
private theorem piece21024 : BD01.scan routes 32 21024 = true := by decide +kernel
private theorem piece21056 : BD01.scan routes 32 21056 = true := by decide +kernel
private theorem piece21088 : BD01.scan routes 32 21088 = true := by decide +kernel
private theorem piece21120 : BD01.scan routes 32 21120 = true := by decide +kernel
private theorem piece21152 : BD01.scan routes 32 21152 = true := by decide +kernel
private theorem piece21184 : BD01.scan routes 32 21184 = true := by decide +kernel
private theorem piece21216 : BD01.scan routes 32 21216 = true := by decide +kernel

theorem checkRoutes20992 : BD01.scan routes 256 20992 = true :=
  (@BD01.combine routes 128 128 20992 (@BD01.combine routes 64 64 20992 (@BD01.combine routes 32 32 20992 piece20992 piece21024) (@BD01.combine routes 32 32 21056 piece21056 piece21088)) (@BD01.combine routes 64 64 21120 (@BD01.combine routes 32 32 21120 piece21120 piece21152) (@BD01.combine routes 32 32 21184 piece21184 piece21216)))

end BinaryDeletion.BD05
