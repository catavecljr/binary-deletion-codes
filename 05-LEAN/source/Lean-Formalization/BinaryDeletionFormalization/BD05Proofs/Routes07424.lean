module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece07424 : BD01.scan routes 32 7424 = true := by decide +kernel
private theorem piece07456 : BD01.scan routes 32 7456 = true := by decide +kernel
private theorem piece07488 : BD01.scan routes 32 7488 = true := by decide +kernel
private theorem piece07520 : BD01.scan routes 32 7520 = true := by decide +kernel
private theorem piece07552 : BD01.scan routes 32 7552 = true := by decide +kernel
private theorem piece07584 : BD01.scan routes 32 7584 = true := by decide +kernel
private theorem piece07616 : BD01.scan routes 32 7616 = true := by decide +kernel
private theorem piece07648 : BD01.scan routes 32 7648 = true := by decide +kernel

theorem checkRoutes07424 : BD01.scan routes 256 7424 = true :=
  (@BD01.combine routes 128 128 7424 (@BD01.combine routes 64 64 7424 (@BD01.combine routes 32 32 7424 piece07424 piece07456) (@BD01.combine routes 32 32 7488 piece07488 piece07520)) (@BD01.combine routes 64 64 7552 (@BD01.combine routes 32 32 7552 piece07552 piece07584) (@BD01.combine routes 32 32 7616 piece07616 piece07648)))

end BinaryDeletion.BD05
