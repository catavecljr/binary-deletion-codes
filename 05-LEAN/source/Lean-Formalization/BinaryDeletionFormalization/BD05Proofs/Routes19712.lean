module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece19712 : BD01.scan routes 32 19712 = true := by decide +kernel
private theorem piece19744 : BD01.scan routes 32 19744 = true := by decide +kernel
private theorem piece19776 : BD01.scan routes 32 19776 = true := by decide +kernel
private theorem piece19808 : BD01.scan routes 32 19808 = true := by decide +kernel
private theorem piece19840 : BD01.scan routes 32 19840 = true := by decide +kernel
private theorem piece19872 : BD01.scan routes 32 19872 = true := by decide +kernel
private theorem piece19904 : BD01.scan routes 32 19904 = true := by decide +kernel
private theorem piece19936 : BD01.scan routes 32 19936 = true := by decide +kernel

theorem checkRoutes19712 : BD01.scan routes 256 19712 = true :=
  (@BD01.combine routes 128 128 19712 (@BD01.combine routes 64 64 19712 (@BD01.combine routes 32 32 19712 piece19712 piece19744) (@BD01.combine routes 32 32 19776 piece19776 piece19808)) (@BD01.combine routes 64 64 19840 (@BD01.combine routes 32 32 19840 piece19840 piece19872) (@BD01.combine routes 32 32 19904 piece19904 piece19936)))

end BinaryDeletion.BD05
