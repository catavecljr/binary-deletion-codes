module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece28160 : BD01.scan routes 32 28160 = true := by decide +kernel
private theorem piece28192 : BD01.scan routes 32 28192 = true := by decide +kernel
private theorem piece28224 : BD01.scan routes 32 28224 = true := by decide +kernel
private theorem piece28256 : BD01.scan routes 32 28256 = true := by decide +kernel
private theorem piece28288 : BD01.scan routes 32 28288 = true := by decide +kernel
private theorem piece28320 : BD01.scan routes 32 28320 = true := by decide +kernel
private theorem piece28352 : BD01.scan routes 32 28352 = true := by decide +kernel
private theorem piece28384 : BD01.scan routes 32 28384 = true := by decide +kernel

theorem checkRoutes28160 : BD01.scan routes 256 28160 = true :=
  (@BD01.combine routes 128 128 28160 (@BD01.combine routes 64 64 28160 (@BD01.combine routes 32 32 28160 piece28160 piece28192) (@BD01.combine routes 32 32 28224 piece28224 piece28256)) (@BD01.combine routes 64 64 28288 (@BD01.combine routes 32 32 28288 piece28288 piece28320) (@BD01.combine routes 32 32 28352 piece28352 piece28384)))

end BinaryDeletion.BD05
