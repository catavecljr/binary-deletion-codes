module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece27904 : BD01.scan routes 32 27904 = true := by decide +kernel
private theorem piece27936 : BD01.scan routes 32 27936 = true := by decide +kernel
private theorem piece27968 : BD01.scan routes 32 27968 = true := by decide +kernel
private theorem piece28000 : BD01.scan routes 32 28000 = true := by decide +kernel
private theorem piece28032 : BD01.scan routes 32 28032 = true := by decide +kernel
private theorem piece28064 : BD01.scan routes 32 28064 = true := by decide +kernel
private theorem piece28096 : BD01.scan routes 32 28096 = true := by decide +kernel
private theorem piece28128 : BD01.scan routes 32 28128 = true := by decide +kernel

theorem checkRoutes27904 : BD01.scan routes 256 27904 = true :=
  (@BD01.combine routes 128 128 27904 (@BD01.combine routes 64 64 27904 (@BD01.combine routes 32 32 27904 piece27904 piece27936) (@BD01.combine routes 32 32 27968 piece27968 piece28000)) (@BD01.combine routes 64 64 28032 (@BD01.combine routes 32 32 28032 piece28032 piece28064) (@BD01.combine routes 32 32 28096 piece28096 piece28128)))

end BinaryDeletion.BD05
