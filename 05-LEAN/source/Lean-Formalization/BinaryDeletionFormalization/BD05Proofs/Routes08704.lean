module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece08704 : BD01.scan routes 32 8704 = true := by decide +kernel
private theorem piece08736 : BD01.scan routes 32 8736 = true := by decide +kernel
private theorem piece08768 : BD01.scan routes 32 8768 = true := by decide +kernel
private theorem piece08800 : BD01.scan routes 32 8800 = true := by decide +kernel
private theorem piece08832 : BD01.scan routes 32 8832 = true := by decide +kernel
private theorem piece08864 : BD01.scan routes 32 8864 = true := by decide +kernel
private theorem piece08896 : BD01.scan routes 32 8896 = true := by decide +kernel
private theorem piece08928 : BD01.scan routes 32 8928 = true := by decide +kernel

theorem checkRoutes08704 : BD01.scan routes 256 8704 = true :=
  (@BD01.combine routes 128 128 8704 (@BD01.combine routes 64 64 8704 (@BD01.combine routes 32 32 8704 piece08704 piece08736) (@BD01.combine routes 32 32 8768 piece08768 piece08800)) (@BD01.combine routes 64 64 8832 (@BD01.combine routes 32 32 8832 piece08832 piece08864) (@BD01.combine routes 32 32 8896 piece08896 piece08928)))

end BinaryDeletion.BD05
