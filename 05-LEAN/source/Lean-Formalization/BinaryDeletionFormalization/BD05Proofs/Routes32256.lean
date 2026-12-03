module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece32256 : BD01.scan routes 32 32256 = true := by decide +kernel
private theorem piece32288 : BD01.scan routes 32 32288 = true := by decide +kernel
private theorem piece32320 : BD01.scan routes 32 32320 = true := by decide +kernel
private theorem piece32352 : BD01.scan routes 32 32352 = true := by decide +kernel
private theorem piece32384 : BD01.scan routes 32 32384 = true := by decide +kernel
private theorem piece32416 : BD01.scan routes 32 32416 = true := by decide +kernel
private theorem piece32448 : BD01.scan routes 32 32448 = true := by decide +kernel
private theorem piece32480 : BD01.scan routes 32 32480 = true := by decide +kernel

theorem checkRoutes32256 : BD01.scan routes 256 32256 = true :=
  (@BD01.combine routes 128 128 32256 (@BD01.combine routes 64 64 32256 (@BD01.combine routes 32 32 32256 piece32256 piece32288) (@BD01.combine routes 32 32 32320 piece32320 piece32352)) (@BD01.combine routes 64 64 32384 (@BD01.combine routes 32 32 32384 piece32384 piece32416) (@BD01.combine routes 32 32 32448 piece32448 piece32480)))

end BinaryDeletion.BD05
