module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece17408 : BD01.scan routes 32 17408 = true := by decide +kernel
private theorem piece17440 : BD01.scan routes 32 17440 = true := by decide +kernel
private theorem piece17472 : BD01.scan routes 32 17472 = true := by decide +kernel
private theorem piece17504 : BD01.scan routes 32 17504 = true := by decide +kernel
private theorem piece17536 : BD01.scan routes 32 17536 = true := by decide +kernel
private theorem piece17568 : BD01.scan routes 32 17568 = true := by decide +kernel
private theorem piece17600 : BD01.scan routes 32 17600 = true := by decide +kernel
private theorem piece17632 : BD01.scan routes 32 17632 = true := by decide +kernel

theorem checkRoutes17408 : BD01.scan routes 256 17408 = true :=
  (@BD01.combine routes 128 128 17408 (@BD01.combine routes 64 64 17408 (@BD01.combine routes 32 32 17408 piece17408 piece17440) (@BD01.combine routes 32 32 17472 piece17472 piece17504)) (@BD01.combine routes 64 64 17536 (@BD01.combine routes 32 32 17536 piece17536 piece17568) (@BD01.combine routes 32 32 17600 piece17600 piece17632)))

end BinaryDeletion.BD05
