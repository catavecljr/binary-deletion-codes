module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece26368 : BD01.scan routes 32 26368 = true := by decide +kernel
private theorem piece26400 : BD01.scan routes 32 26400 = true := by decide +kernel
private theorem piece26432 : BD01.scan routes 32 26432 = true := by decide +kernel
private theorem piece26464 : BD01.scan routes 32 26464 = true := by decide +kernel
private theorem piece26496 : BD01.scan routes 32 26496 = true := by decide +kernel
private theorem piece26528 : BD01.scan routes 32 26528 = true := by decide +kernel
private theorem piece26560 : BD01.scan routes 32 26560 = true := by decide +kernel
private theorem piece26592 : BD01.scan routes 32 26592 = true := by decide +kernel

theorem checkRoutes26368 : BD01.scan routes 256 26368 = true :=
  (@BD01.combine routes 128 128 26368 (@BD01.combine routes 64 64 26368 (@BD01.combine routes 32 32 26368 piece26368 piece26400) (@BD01.combine routes 32 32 26432 piece26432 piece26464)) (@BD01.combine routes 64 64 26496 (@BD01.combine routes 32 32 26496 piece26496 piece26528) (@BD01.combine routes 32 32 26560 piece26560 piece26592)))

end BinaryDeletion.BD05
