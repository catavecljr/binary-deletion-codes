module

public import BinaryDeletionFormalization.BD03Data

public section
namespace BinaryDeletion.BD03

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece02816 : BD01.scan routes 32 2816 = true := by decide +kernel
private theorem piece02848 : BD01.scan routes 32 2848 = true := by decide +kernel
private theorem piece02880 : BD01.scan routes 32 2880 = true := by decide +kernel
private theorem piece02912 : BD01.scan routes 32 2912 = true := by decide +kernel
private theorem piece02944 : BD01.scan routes 32 2944 = true := by decide +kernel
private theorem piece02976 : BD01.scan routes 32 2976 = true := by decide +kernel
private theorem piece03008 : BD01.scan routes 32 3008 = true := by decide +kernel
private theorem piece03040 : BD01.scan routes 32 3040 = true := by decide +kernel

theorem checkRoutes02816 : BD01.scan routes 256 2816 = true :=
  (@BD01.combine routes 128 128 2816 (@BD01.combine routes 64 64 2816 (@BD01.combine routes 32 32 2816 piece02816 piece02848) (@BD01.combine routes 32 32 2880 piece02880 piece02912)) (@BD01.combine routes 64 64 2944 (@BD01.combine routes 32 32 2944 piece02944 piece02976) (@BD01.combine routes 32 32 3008 piece03008 piece03040)))

end BinaryDeletion.BD03
