module

public import BinaryDeletionFormalization.BD03Data

public section
namespace BinaryDeletion.BD03

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece05888 : BD01.scan routes 32 5888 = true := by decide +kernel
private theorem piece05920 : BD01.scan routes 32 5920 = true := by decide +kernel
private theorem piece05952 : BD01.scan routes 32 5952 = true := by decide +kernel
private theorem piece05984 : BD01.scan routes 32 5984 = true := by decide +kernel
private theorem piece06016 : BD01.scan routes 32 6016 = true := by decide +kernel
private theorem piece06048 : BD01.scan routes 32 6048 = true := by decide +kernel
private theorem piece06080 : BD01.scan routes 32 6080 = true := by decide +kernel
private theorem piece06112 : BD01.scan routes 32 6112 = true := by decide +kernel

theorem checkRoutes05888 : BD01.scan routes 256 5888 = true :=
  (@BD01.combine routes 128 128 5888 (@BD01.combine routes 64 64 5888 (@BD01.combine routes 32 32 5888 piece05888 piece05920) (@BD01.combine routes 32 32 5952 piece05952 piece05984)) (@BD01.combine routes 64 64 6016 (@BD01.combine routes 32 32 6016 piece06016 piece06048) (@BD01.combine routes 32 32 6080 piece06080 piece06112)))

end BinaryDeletion.BD03
