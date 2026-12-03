module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece27648 : BD01.scan routes 32 27648 = true := by decide +kernel
private theorem piece27680 : BD01.scan routes 32 27680 = true := by decide +kernel
private theorem piece27712 : BD01.scan routes 32 27712 = true := by decide +kernel
private theorem piece27744 : BD01.scan routes 32 27744 = true := by decide +kernel
private theorem piece27776 : BD01.scan routes 32 27776 = true := by decide +kernel
private theorem piece27808 : BD01.scan routes 32 27808 = true := by decide +kernel
private theorem piece27840 : BD01.scan routes 32 27840 = true := by decide +kernel
private theorem piece27872 : BD01.scan routes 32 27872 = true := by decide +kernel

theorem checkRoutes27648 : BD01.scan routes 256 27648 = true :=
  (@BD01.combine routes 128 128 27648 (@BD01.combine routes 64 64 27648 (@BD01.combine routes 32 32 27648 piece27648 piece27680) (@BD01.combine routes 32 32 27712 piece27712 piece27744)) (@BD01.combine routes 64 64 27776 (@BD01.combine routes 32 32 27776 piece27776 piece27808) (@BD01.combine routes 32 32 27840 piece27840 piece27872)))

end BinaryDeletion.BD05
