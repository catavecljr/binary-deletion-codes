module

public import BinaryDeletionFormalization.BD03Data

public section
namespace BinaryDeletion.BD03

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece03840 : BD01.scan routes 32 3840 = true := by decide +kernel
private theorem piece03872 : BD01.scan routes 32 3872 = true := by decide +kernel
private theorem piece03904 : BD01.scan routes 32 3904 = true := by decide +kernel
private theorem piece03936 : BD01.scan routes 32 3936 = true := by decide +kernel
private theorem piece03968 : BD01.scan routes 32 3968 = true := by decide +kernel
private theorem piece04000 : BD01.scan routes 32 4000 = true := by decide +kernel
private theorem piece04032 : BD01.scan routes 32 4032 = true := by decide +kernel
private theorem piece04064 : BD01.scan routes 32 4064 = true := by decide +kernel

theorem checkRoutes03840 : BD01.scan routes 256 3840 = true :=
  (@BD01.combine routes 128 128 3840 (@BD01.combine routes 64 64 3840 (@BD01.combine routes 32 32 3840 piece03840 piece03872) (@BD01.combine routes 32 32 3904 piece03904 piece03936)) (@BD01.combine routes 64 64 3968 (@BD01.combine routes 32 32 3968 piece03968 piece04000) (@BD01.combine routes 32 32 4032 piece04032 piece04064)))

end BinaryDeletion.BD03
