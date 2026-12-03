module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece14080 : BD01.scan routes 32 14080 = true := by decide +kernel
private theorem piece14112 : BD01.scan routes 32 14112 = true := by decide +kernel
private theorem piece14144 : BD01.scan routes 32 14144 = true := by decide +kernel
private theorem piece14176 : BD01.scan routes 32 14176 = true := by decide +kernel
private theorem piece14208 : BD01.scan routes 32 14208 = true := by decide +kernel
private theorem piece14240 : BD01.scan routes 32 14240 = true := by decide +kernel
private theorem piece14272 : BD01.scan routes 32 14272 = true := by decide +kernel
private theorem piece14304 : BD01.scan routes 32 14304 = true := by decide +kernel

theorem checkRoutes14080 : BD01.scan routes 256 14080 = true :=
  (@BD01.combine routes 128 128 14080 (@BD01.combine routes 64 64 14080 (@BD01.combine routes 32 32 14080 piece14080 piece14112) (@BD01.combine routes 32 32 14144 piece14144 piece14176)) (@BD01.combine routes 64 64 14208 (@BD01.combine routes 32 32 14208 piece14208 piece14240) (@BD01.combine routes 32 32 14272 piece14272 piece14304)))

end BinaryDeletion.BD05
