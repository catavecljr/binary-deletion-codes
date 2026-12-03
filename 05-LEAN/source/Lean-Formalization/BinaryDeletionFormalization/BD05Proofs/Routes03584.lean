module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece03584 : BD01.scan routes 32 3584 = true := by decide +kernel
private theorem piece03616 : BD01.scan routes 32 3616 = true := by decide +kernel
private theorem piece03648 : BD01.scan routes 32 3648 = true := by decide +kernel
private theorem piece03680 : BD01.scan routes 32 3680 = true := by decide +kernel
private theorem piece03712 : BD01.scan routes 32 3712 = true := by decide +kernel
private theorem piece03744 : BD01.scan routes 32 3744 = true := by decide +kernel
private theorem piece03776 : BD01.scan routes 32 3776 = true := by decide +kernel
private theorem piece03808 : BD01.scan routes 32 3808 = true := by decide +kernel

theorem checkRoutes03584 : BD01.scan routes 256 3584 = true :=
  (@BD01.combine routes 128 128 3584 (@BD01.combine routes 64 64 3584 (@BD01.combine routes 32 32 3584 piece03584 piece03616) (@BD01.combine routes 32 32 3648 piece03648 piece03680)) (@BD01.combine routes 64 64 3712 (@BD01.combine routes 32 32 3712 piece03712 piece03744) (@BD01.combine routes 32 32 3776 piece03776 piece03808)))

end BinaryDeletion.BD05
