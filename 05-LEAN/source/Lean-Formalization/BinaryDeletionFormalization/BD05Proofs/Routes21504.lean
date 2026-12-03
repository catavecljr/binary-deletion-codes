module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece21504 : BD01.scan routes 32 21504 = true := by decide +kernel
private theorem piece21536 : BD01.scan routes 32 21536 = true := by decide +kernel
private theorem piece21568 : BD01.scan routes 32 21568 = true := by decide +kernel
private theorem piece21600 : BD01.scan routes 32 21600 = true := by decide +kernel
private theorem piece21632 : BD01.scan routes 32 21632 = true := by decide +kernel
private theorem piece21664 : BD01.scan routes 32 21664 = true := by decide +kernel
private theorem piece21696 : BD01.scan routes 32 21696 = true := by decide +kernel
private theorem piece21728 : BD01.scan routes 32 21728 = true := by decide +kernel

theorem checkRoutes21504 : BD01.scan routes 256 21504 = true :=
  (@BD01.combine routes 128 128 21504 (@BD01.combine routes 64 64 21504 (@BD01.combine routes 32 32 21504 piece21504 piece21536) (@BD01.combine routes 32 32 21568 piece21568 piece21600)) (@BD01.combine routes 64 64 21632 (@BD01.combine routes 32 32 21632 piece21632 piece21664) (@BD01.combine routes 32 32 21696 piece21696 piece21728)))

end BinaryDeletion.BD05
