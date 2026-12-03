module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece08192 : BD01.scan routes 32 8192 = true := by decide +kernel
private theorem piece08224 : BD01.scan routes 32 8224 = true := by decide +kernel
private theorem piece08256 : BD01.scan routes 32 8256 = true := by decide +kernel
private theorem piece08288 : BD01.scan routes 32 8288 = true := by decide +kernel
private theorem piece08320 : BD01.scan routes 32 8320 = true := by decide +kernel
private theorem piece08352 : BD01.scan routes 32 8352 = true := by decide +kernel
private theorem piece08384 : BD01.scan routes 32 8384 = true := by decide +kernel
private theorem piece08416 : BD01.scan routes 32 8416 = true := by decide +kernel

theorem checkRoutes08192 : BD01.scan routes 256 8192 = true :=
  (@BD01.combine routes 128 128 8192 (@BD01.combine routes 64 64 8192 (@BD01.combine routes 32 32 8192 piece08192 piece08224) (@BD01.combine routes 32 32 8256 piece08256 piece08288)) (@BD01.combine routes 64 64 8320 (@BD01.combine routes 32 32 8320 piece08320 piece08352) (@BD01.combine routes 32 32 8384 piece08384 piece08416)))

end BinaryDeletion.BD05
