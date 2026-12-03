module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice07296 : BD01.scan tile 8 7296 = true := by decide +kernel
private theorem slice07304 : BD01.scan tile 8 7304 = true := by decide +kernel
private theorem slice07312 : BD01.scan tile 8 7312 = true := by decide +kernel
private theorem slice07320 : BD01.scan tile 8 7320 = true := by decide +kernel
private theorem slice07328 : BD01.scan tile 8 7328 = true := by decide +kernel
private theorem slice07336 : BD01.scan tile 8 7336 = true := by decide +kernel
private theorem slice07344 : BD01.scan tile 8 7344 = true := by decide +kernel
private theorem slice07352 : BD01.scan tile 8 7352 = true := by decide +kernel

theorem checkOwnerGrid07296 : BD01.scan tile 64 7296 = true :=
  (@BD01.combine tile 32 32 7296 (@BD01.combine tile 16 16 7296 (@BD01.combine tile 8 8 7296 slice07296 slice07304) (@BD01.combine tile 8 8 7312 slice07312 slice07320)) (@BD01.combine tile 16 16 7328 (@BD01.combine tile 8 8 7328 slice07328 slice07336) (@BD01.combine tile 8 8 7344 slice07344 slice07352)))

end BinaryDeletion.BD05
