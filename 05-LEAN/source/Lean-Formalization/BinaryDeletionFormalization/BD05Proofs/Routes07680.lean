module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece07680 : BD01.scan routes 32 7680 = true := by decide +kernel
private theorem piece07712 : BD01.scan routes 32 7712 = true := by decide +kernel
private theorem piece07744 : BD01.scan routes 32 7744 = true := by decide +kernel
private theorem piece07776 : BD01.scan routes 32 7776 = true := by decide +kernel
private theorem piece07808 : BD01.scan routes 32 7808 = true := by decide +kernel
private theorem piece07840 : BD01.scan routes 32 7840 = true := by decide +kernel
private theorem piece07872 : BD01.scan routes 32 7872 = true := by decide +kernel
private theorem piece07904 : BD01.scan routes 32 7904 = true := by decide +kernel

theorem checkRoutes07680 : BD01.scan routes 256 7680 = true :=
  (@BD01.combine routes 128 128 7680 (@BD01.combine routes 64 64 7680 (@BD01.combine routes 32 32 7680 piece07680 piece07712) (@BD01.combine routes 32 32 7744 piece07744 piece07776)) (@BD01.combine routes 64 64 7808 (@BD01.combine routes 32 32 7808 piece07808 piece07840) (@BD01.combine routes 32 32 7872 piece07872 piece07904)))

end BinaryDeletion.BD05
