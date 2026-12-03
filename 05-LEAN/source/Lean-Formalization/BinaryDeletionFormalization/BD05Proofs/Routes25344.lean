module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece25344 : BD01.scan routes 32 25344 = true := by decide +kernel
private theorem piece25376 : BD01.scan routes 32 25376 = true := by decide +kernel
private theorem piece25408 : BD01.scan routes 32 25408 = true := by decide +kernel
private theorem piece25440 : BD01.scan routes 32 25440 = true := by decide +kernel
private theorem piece25472 : BD01.scan routes 32 25472 = true := by decide +kernel
private theorem piece25504 : BD01.scan routes 32 25504 = true := by decide +kernel
private theorem piece25536 : BD01.scan routes 32 25536 = true := by decide +kernel
private theorem piece25568 : BD01.scan routes 32 25568 = true := by decide +kernel

theorem checkRoutes25344 : BD01.scan routes 256 25344 = true :=
  (@BD01.combine routes 128 128 25344 (@BD01.combine routes 64 64 25344 (@BD01.combine routes 32 32 25344 piece25344 piece25376) (@BD01.combine routes 32 32 25408 piece25408 piece25440)) (@BD01.combine routes 64 64 25472 (@BD01.combine routes 32 32 25472 piece25472 piece25504) (@BD01.combine routes 32 32 25536 piece25536 piece25568)))

end BinaryDeletion.BD05
