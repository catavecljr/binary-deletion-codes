module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece13056 : BD01.scan routes 32 13056 = true := by decide +kernel
private theorem piece13088 : BD01.scan routes 32 13088 = true := by decide +kernel
private theorem piece13120 : BD01.scan routes 32 13120 = true := by decide +kernel
private theorem piece13152 : BD01.scan routes 32 13152 = true := by decide +kernel
private theorem piece13184 : BD01.scan routes 32 13184 = true := by decide +kernel
private theorem piece13216 : BD01.scan routes 32 13216 = true := by decide +kernel
private theorem piece13248 : BD01.scan routes 32 13248 = true := by decide +kernel
private theorem piece13280 : BD01.scan routes 32 13280 = true := by decide +kernel

theorem checkRoutes13056 : BD01.scan routes 256 13056 = true :=
  (@BD01.combine routes 128 128 13056 (@BD01.combine routes 64 64 13056 (@BD01.combine routes 32 32 13056 piece13056 piece13088) (@BD01.combine routes 32 32 13120 piece13120 piece13152)) (@BD01.combine routes 64 64 13184 (@BD01.combine routes 32 32 13184 piece13184 piece13216) (@BD01.combine routes 32 32 13248 piece13248 piece13280)))

end BinaryDeletion.BD05
