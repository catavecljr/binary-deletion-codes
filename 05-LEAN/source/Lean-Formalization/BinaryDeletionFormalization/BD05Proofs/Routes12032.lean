module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece12032 : BD01.scan routes 32 12032 = true := by decide +kernel
private theorem piece12064 : BD01.scan routes 32 12064 = true := by decide +kernel
private theorem piece12096 : BD01.scan routes 32 12096 = true := by decide +kernel
private theorem piece12128 : BD01.scan routes 32 12128 = true := by decide +kernel
private theorem piece12160 : BD01.scan routes 32 12160 = true := by decide +kernel
private theorem piece12192 : BD01.scan routes 32 12192 = true := by decide +kernel
private theorem piece12224 : BD01.scan routes 32 12224 = true := by decide +kernel
private theorem piece12256 : BD01.scan routes 32 12256 = true := by decide +kernel

theorem checkRoutes12032 : BD01.scan routes 256 12032 = true :=
  (@BD01.combine routes 128 128 12032 (@BD01.combine routes 64 64 12032 (@BD01.combine routes 32 32 12032 piece12032 piece12064) (@BD01.combine routes 32 32 12096 piece12096 piece12128)) (@BD01.combine routes 64 64 12160 (@BD01.combine routes 32 32 12160 piece12160 piece12192) (@BD01.combine routes 32 32 12224 piece12224 piece12256)))

end BinaryDeletion.BD05
