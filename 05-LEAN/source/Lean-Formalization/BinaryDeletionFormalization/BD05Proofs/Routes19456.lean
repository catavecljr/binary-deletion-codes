module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece19456 : BD01.scan routes 32 19456 = true := by decide +kernel
private theorem piece19488 : BD01.scan routes 32 19488 = true := by decide +kernel
private theorem piece19520 : BD01.scan routes 32 19520 = true := by decide +kernel
private theorem piece19552 : BD01.scan routes 32 19552 = true := by decide +kernel
private theorem piece19584 : BD01.scan routes 32 19584 = true := by decide +kernel
private theorem piece19616 : BD01.scan routes 32 19616 = true := by decide +kernel
private theorem piece19648 : BD01.scan routes 32 19648 = true := by decide +kernel
private theorem piece19680 : BD01.scan routes 32 19680 = true := by decide +kernel

theorem checkRoutes19456 : BD01.scan routes 256 19456 = true :=
  (@BD01.combine routes 128 128 19456 (@BD01.combine routes 64 64 19456 (@BD01.combine routes 32 32 19456 piece19456 piece19488) (@BD01.combine routes 32 32 19520 piece19520 piece19552)) (@BD01.combine routes 64 64 19584 (@BD01.combine routes 32 32 19584 piece19584 piece19616) (@BD01.combine routes 32 32 19648 piece19648 piece19680)))

end BinaryDeletion.BD05
