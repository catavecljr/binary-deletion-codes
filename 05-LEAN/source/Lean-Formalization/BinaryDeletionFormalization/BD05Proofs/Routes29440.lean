module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece29440 : BD01.scan routes 32 29440 = true := by decide +kernel
private theorem piece29472 : BD01.scan routes 32 29472 = true := by decide +kernel
private theorem piece29504 : BD01.scan routes 32 29504 = true := by decide +kernel
private theorem piece29536 : BD01.scan routes 32 29536 = true := by decide +kernel
private theorem piece29568 : BD01.scan routes 32 29568 = true := by decide +kernel
private theorem piece29600 : BD01.scan routes 32 29600 = true := by decide +kernel
private theorem piece29632 : BD01.scan routes 32 29632 = true := by decide +kernel
private theorem piece29664 : BD01.scan routes 32 29664 = true := by decide +kernel

theorem checkRoutes29440 : BD01.scan routes 256 29440 = true :=
  (@BD01.combine routes 128 128 29440 (@BD01.combine routes 64 64 29440 (@BD01.combine routes 32 32 29440 piece29440 piece29472) (@BD01.combine routes 32 32 29504 piece29504 piece29536)) (@BD01.combine routes 64 64 29568 (@BD01.combine routes 32 32 29568 piece29568 piece29600) (@BD01.combine routes 32 32 29632 piece29632 piece29664)))

end BinaryDeletion.BD05
