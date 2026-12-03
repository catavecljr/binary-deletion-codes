module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece27392 : BD01.scan routes 32 27392 = true := by decide +kernel
private theorem piece27424 : BD01.scan routes 32 27424 = true := by decide +kernel
private theorem piece27456 : BD01.scan routes 32 27456 = true := by decide +kernel
private theorem piece27488 : BD01.scan routes 32 27488 = true := by decide +kernel
private theorem piece27520 : BD01.scan routes 32 27520 = true := by decide +kernel
private theorem piece27552 : BD01.scan routes 32 27552 = true := by decide +kernel
private theorem piece27584 : BD01.scan routes 32 27584 = true := by decide +kernel
private theorem piece27616 : BD01.scan routes 32 27616 = true := by decide +kernel

theorem checkRoutes27392 : BD01.scan routes 256 27392 = true :=
  (@BD01.combine routes 128 128 27392 (@BD01.combine routes 64 64 27392 (@BD01.combine routes 32 32 27392 piece27392 piece27424) (@BD01.combine routes 32 32 27456 piece27456 piece27488)) (@BD01.combine routes 64 64 27520 (@BD01.combine routes 32 32 27520 piece27520 piece27552) (@BD01.combine routes 32 32 27584 piece27584 piece27616)))

end BinaryDeletion.BD05
