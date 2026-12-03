module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice07424 : BD01.scan tile 8 7424 = true := by decide +kernel
private theorem slice07432 : BD01.scan tile 8 7432 = true := by decide +kernel
private theorem slice07440 : BD01.scan tile 8 7440 = true := by decide +kernel
private theorem slice07448 : BD01.scan tile 8 7448 = true := by decide +kernel
private theorem slice07456 : BD01.scan tile 8 7456 = true := by decide +kernel
private theorem slice07464 : BD01.scan tile 8 7464 = true := by decide +kernel
private theorem slice07472 : BD01.scan tile 8 7472 = true := by decide +kernel
private theorem slice07480 : BD01.scan tile 8 7480 = true := by decide +kernel

theorem checkOwnerGrid07424 : BD01.scan tile 64 7424 = true :=
  (@BD01.combine tile 32 32 7424 (@BD01.combine tile 16 16 7424 (@BD01.combine tile 8 8 7424 slice07424 slice07432) (@BD01.combine tile 8 8 7440 slice07440 slice07448)) (@BD01.combine tile 16 16 7456 (@BD01.combine tile 8 8 7456 slice07456 slice07464) (@BD01.combine tile 8 8 7472 slice07472 slice07480)))

end BinaryDeletion.BD05
