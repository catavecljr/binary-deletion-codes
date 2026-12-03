module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece02304 : BD01.scan routes 32 2304 = true := by decide +kernel
private theorem piece02336 : BD01.scan routes 32 2336 = true := by decide +kernel
private theorem piece02368 : BD01.scan routes 32 2368 = true := by decide +kernel
private theorem piece02400 : BD01.scan routes 32 2400 = true := by decide +kernel
private theorem piece02432 : BD01.scan routes 32 2432 = true := by decide +kernel
private theorem piece02464 : BD01.scan routes 32 2464 = true := by decide +kernel
private theorem piece02496 : BD01.scan routes 32 2496 = true := by decide +kernel
private theorem piece02528 : BD01.scan routes 32 2528 = true := by decide +kernel

theorem checkRoutes02304 : BD01.scan routes 256 2304 = true :=
  (@BD01.combine routes 128 128 2304 (@BD01.combine routes 64 64 2304 (@BD01.combine routes 32 32 2304 piece02304 piece02336) (@BD01.combine routes 32 32 2368 piece02368 piece02400)) (@BD01.combine routes 64 64 2432 (@BD01.combine routes 32 32 2432 piece02432 piece02464) (@BD01.combine routes 32 32 2496 piece02496 piece02528)))

end BinaryDeletion.BD05
