module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece15872 : BD01.scan routes 32 15872 = true := by decide +kernel
private theorem piece15904 : BD01.scan routes 32 15904 = true := by decide +kernel
private theorem piece15936 : BD01.scan routes 32 15936 = true := by decide +kernel
private theorem piece15968 : BD01.scan routes 32 15968 = true := by decide +kernel
private theorem piece16000 : BD01.scan routes 32 16000 = true := by decide +kernel
private theorem piece16032 : BD01.scan routes 32 16032 = true := by decide +kernel
private theorem piece16064 : BD01.scan routes 32 16064 = true := by decide +kernel
private theorem piece16096 : BD01.scan routes 32 16096 = true := by decide +kernel

theorem checkRoutes15872 : BD01.scan routes 256 15872 = true :=
  (@BD01.combine routes 128 128 15872 (@BD01.combine routes 64 64 15872 (@BD01.combine routes 32 32 15872 piece15872 piece15904) (@BD01.combine routes 32 32 15936 piece15936 piece15968)) (@BD01.combine routes 64 64 16000 (@BD01.combine routes 32 32 16000 piece16000 piece16032) (@BD01.combine routes 32 32 16064 piece16064 piece16096)))

end BinaryDeletion.BD05
