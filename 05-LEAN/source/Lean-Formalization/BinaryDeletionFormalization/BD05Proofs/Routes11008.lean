module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece11008 : BD01.scan routes 32 11008 = true := by decide +kernel
private theorem piece11040 : BD01.scan routes 32 11040 = true := by decide +kernel
private theorem piece11072 : BD01.scan routes 32 11072 = true := by decide +kernel
private theorem piece11104 : BD01.scan routes 32 11104 = true := by decide +kernel
private theorem piece11136 : BD01.scan routes 32 11136 = true := by decide +kernel
private theorem piece11168 : BD01.scan routes 32 11168 = true := by decide +kernel
private theorem piece11200 : BD01.scan routes 32 11200 = true := by decide +kernel
private theorem piece11232 : BD01.scan routes 32 11232 = true := by decide +kernel

theorem checkRoutes11008 : BD01.scan routes 256 11008 = true :=
  (@BD01.combine routes 128 128 11008 (@BD01.combine routes 64 64 11008 (@BD01.combine routes 32 32 11008 piece11008 piece11040) (@BD01.combine routes 32 32 11072 piece11072 piece11104)) (@BD01.combine routes 64 64 11136 (@BD01.combine routes 32 32 11136 piece11136 piece11168) (@BD01.combine routes 32 32 11200 piece11200 piece11232)))

end BinaryDeletion.BD05
