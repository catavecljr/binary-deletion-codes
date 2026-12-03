module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece23296 : BD01.scan routes 32 23296 = true := by decide +kernel
private theorem piece23328 : BD01.scan routes 32 23328 = true := by decide +kernel
private theorem piece23360 : BD01.scan routes 32 23360 = true := by decide +kernel
private theorem piece23392 : BD01.scan routes 32 23392 = true := by decide +kernel
private theorem piece23424 : BD01.scan routes 32 23424 = true := by decide +kernel
private theorem piece23456 : BD01.scan routes 32 23456 = true := by decide +kernel
private theorem piece23488 : BD01.scan routes 32 23488 = true := by decide +kernel
private theorem piece23520 : BD01.scan routes 32 23520 = true := by decide +kernel

theorem checkRoutes23296 : BD01.scan routes 256 23296 = true :=
  (@BD01.combine routes 128 128 23296 (@BD01.combine routes 64 64 23296 (@BD01.combine routes 32 32 23296 piece23296 piece23328) (@BD01.combine routes 32 32 23360 piece23360 piece23392)) (@BD01.combine routes 64 64 23424 (@BD01.combine routes 32 32 23424 piece23424 piece23456) (@BD01.combine routes 32 32 23488 piece23488 piece23520)))

end BinaryDeletion.BD05
