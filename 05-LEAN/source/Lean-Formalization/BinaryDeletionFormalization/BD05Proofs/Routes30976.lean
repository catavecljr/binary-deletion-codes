module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece30976 : BD01.scan routes 32 30976 = true := by decide +kernel
private theorem piece31008 : BD01.scan routes 32 31008 = true := by decide +kernel
private theorem piece31040 : BD01.scan routes 32 31040 = true := by decide +kernel
private theorem piece31072 : BD01.scan routes 32 31072 = true := by decide +kernel
private theorem piece31104 : BD01.scan routes 32 31104 = true := by decide +kernel
private theorem piece31136 : BD01.scan routes 32 31136 = true := by decide +kernel
private theorem piece31168 : BD01.scan routes 32 31168 = true := by decide +kernel
private theorem piece31200 : BD01.scan routes 32 31200 = true := by decide +kernel

theorem checkRoutes30976 : BD01.scan routes 256 30976 = true :=
  (@BD01.combine routes 128 128 30976 (@BD01.combine routes 64 64 30976 (@BD01.combine routes 32 32 30976 piece30976 piece31008) (@BD01.combine routes 32 32 31040 piece31040 piece31072)) (@BD01.combine routes 64 64 31104 (@BD01.combine routes 32 32 31104 piece31104 piece31136) (@BD01.combine routes 32 32 31168 piece31168 piece31200)))

end BinaryDeletion.BD05
