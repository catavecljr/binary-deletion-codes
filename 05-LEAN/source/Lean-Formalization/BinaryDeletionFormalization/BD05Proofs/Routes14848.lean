module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece14848 : BD01.scan routes 32 14848 = true := by decide +kernel
private theorem piece14880 : BD01.scan routes 32 14880 = true := by decide +kernel
private theorem piece14912 : BD01.scan routes 32 14912 = true := by decide +kernel
private theorem piece14944 : BD01.scan routes 32 14944 = true := by decide +kernel
private theorem piece14976 : BD01.scan routes 32 14976 = true := by decide +kernel
private theorem piece15008 : BD01.scan routes 32 15008 = true := by decide +kernel
private theorem piece15040 : BD01.scan routes 32 15040 = true := by decide +kernel
private theorem piece15072 : BD01.scan routes 32 15072 = true := by decide +kernel

theorem checkRoutes14848 : BD01.scan routes 256 14848 = true :=
  (@BD01.combine routes 128 128 14848 (@BD01.combine routes 64 64 14848 (@BD01.combine routes 32 32 14848 piece14848 piece14880) (@BD01.combine routes 32 32 14912 piece14912 piece14944)) (@BD01.combine routes 64 64 14976 (@BD01.combine routes 32 32 14976 piece14976 piece15008) (@BD01.combine routes 32 32 15040 piece15040 piece15072)))

end BinaryDeletion.BD05
