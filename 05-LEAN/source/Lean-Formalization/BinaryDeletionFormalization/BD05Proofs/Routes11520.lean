module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece11520 : BD01.scan routes 32 11520 = true := by decide +kernel
private theorem piece11552 : BD01.scan routes 32 11552 = true := by decide +kernel
private theorem piece11584 : BD01.scan routes 32 11584 = true := by decide +kernel
private theorem piece11616 : BD01.scan routes 32 11616 = true := by decide +kernel
private theorem piece11648 : BD01.scan routes 32 11648 = true := by decide +kernel
private theorem piece11680 : BD01.scan routes 32 11680 = true := by decide +kernel
private theorem piece11712 : BD01.scan routes 32 11712 = true := by decide +kernel
private theorem piece11744 : BD01.scan routes 32 11744 = true := by decide +kernel

theorem checkRoutes11520 : BD01.scan routes 256 11520 = true :=
  (@BD01.combine routes 128 128 11520 (@BD01.combine routes 64 64 11520 (@BD01.combine routes 32 32 11520 piece11520 piece11552) (@BD01.combine routes 32 32 11584 piece11584 piece11616)) (@BD01.combine routes 64 64 11648 (@BD01.combine routes 32 32 11648 piece11648 piece11680) (@BD01.combine routes 32 32 11712 piece11712 piece11744)))

end BinaryDeletion.BD05
