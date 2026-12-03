module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece05376 : BD01.scan routes 32 5376 = true := by decide +kernel
private theorem piece05408 : BD01.scan routes 32 5408 = true := by decide +kernel
private theorem piece05440 : BD01.scan routes 32 5440 = true := by decide +kernel
private theorem piece05472 : BD01.scan routes 32 5472 = true := by decide +kernel
private theorem piece05504 : BD01.scan routes 32 5504 = true := by decide +kernel
private theorem piece05536 : BD01.scan routes 32 5536 = true := by decide +kernel
private theorem piece05568 : BD01.scan routes 32 5568 = true := by decide +kernel
private theorem piece05600 : BD01.scan routes 32 5600 = true := by decide +kernel

theorem checkRoutes05376 : BD01.scan routes 256 5376 = true :=
  (@BD01.combine routes 128 128 5376 (@BD01.combine routes 64 64 5376 (@BD01.combine routes 32 32 5376 piece05376 piece05408) (@BD01.combine routes 32 32 5440 piece05440 piece05472)) (@BD01.combine routes 64 64 5504 (@BD01.combine routes 32 32 5504 piece05504 piece05536) (@BD01.combine routes 32 32 5568 piece05568 piece05600)))

end BinaryDeletion.BD05
