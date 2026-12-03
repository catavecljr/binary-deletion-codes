module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece13824 : BD01.scan routes 32 13824 = true := by decide +kernel
private theorem piece13856 : BD01.scan routes 32 13856 = true := by decide +kernel
private theorem piece13888 : BD01.scan routes 32 13888 = true := by decide +kernel
private theorem piece13920 : BD01.scan routes 32 13920 = true := by decide +kernel
private theorem piece13952 : BD01.scan routes 32 13952 = true := by decide +kernel
private theorem piece13984 : BD01.scan routes 32 13984 = true := by decide +kernel
private theorem piece14016 : BD01.scan routes 32 14016 = true := by decide +kernel
private theorem piece14048 : BD01.scan routes 32 14048 = true := by decide +kernel

theorem checkRoutes13824 : BD01.scan routes 256 13824 = true :=
  (@BD01.combine routes 128 128 13824 (@BD01.combine routes 64 64 13824 (@BD01.combine routes 32 32 13824 piece13824 piece13856) (@BD01.combine routes 32 32 13888 piece13888 piece13920)) (@BD01.combine routes 64 64 13952 (@BD01.combine routes 32 32 13952 piece13952 piece13984) (@BD01.combine routes 32 32 14016 piece14016 piece14048)))

end BinaryDeletion.BD05
