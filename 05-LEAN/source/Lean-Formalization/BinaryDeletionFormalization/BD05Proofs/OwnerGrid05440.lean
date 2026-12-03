module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice05440 : BD01.scan tile 8 5440 = true := by decide +kernel
private theorem slice05448 : BD01.scan tile 8 5448 = true := by decide +kernel
private theorem slice05456 : BD01.scan tile 8 5456 = true := by decide +kernel
private theorem slice05464 : BD01.scan tile 8 5464 = true := by decide +kernel
private theorem slice05472 : BD01.scan tile 8 5472 = true := by decide +kernel
private theorem slice05480 : BD01.scan tile 8 5480 = true := by decide +kernel
private theorem slice05488 : BD01.scan tile 8 5488 = true := by decide +kernel
private theorem slice05496 : BD01.scan tile 8 5496 = true := by decide +kernel

theorem checkOwnerGrid05440 : BD01.scan tile 64 5440 = true :=
  (@BD01.combine tile 32 32 5440 (@BD01.combine tile 16 16 5440 (@BD01.combine tile 8 8 5440 slice05440 slice05448) (@BD01.combine tile 8 8 5456 slice05456 slice05464)) (@BD01.combine tile 16 16 5472 (@BD01.combine tile 8 8 5472 slice05472 slice05480) (@BD01.combine tile 8 8 5488 slice05488 slice05496)))

end BinaryDeletion.BD05
