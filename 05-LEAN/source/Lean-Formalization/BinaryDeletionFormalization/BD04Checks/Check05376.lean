module

public import BinaryDeletionFormalization.BD04Weights

public section
namespace BinaryDeletion.BD04

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice05376 : BD01.scan qualifies 32 5376 = true := by decide +kernel
private theorem slice05408 : BD01.scan qualifies 32 5408 = true := by decide +kernel
private theorem slice05440 : BD01.scan qualifies 32 5440 = true := by decide +kernel
private theorem slice05472 : BD01.scan qualifies 32 5472 = true := by decide +kernel
private theorem slice05504 : BD01.scan qualifies 32 5504 = true := by decide +kernel
private theorem slice05536 : BD01.scan qualifies 32 5536 = true := by decide +kernel
private theorem slice05568 : BD01.scan qualifies 32 5568 = true := by decide +kernel
private theorem slice05600 : BD01.scan qualifies 32 5600 = true := by decide +kernel

theorem check05376 : BD01.scan qualifies 256 5376 = true :=
  (@BD01.combine qualifies 128 128 5376 (@BD01.combine qualifies 64 64 5376 (@BD01.combine qualifies 32 32 5376 slice05376 slice05408) (@BD01.combine qualifies 32 32 5440 slice05440 slice05472)) (@BD01.combine qualifies 64 64 5504 (@BD01.combine qualifies 32 32 5504 slice05504 slice05536) (@BD01.combine qualifies 32 32 5568 slice05568 slice05600)))

end BinaryDeletion.BD04
