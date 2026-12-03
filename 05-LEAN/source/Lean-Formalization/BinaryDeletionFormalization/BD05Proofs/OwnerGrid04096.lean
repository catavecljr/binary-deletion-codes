module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice04096 : BD01.scan tile 8 4096 = true := by decide +kernel
private theorem slice04104 : BD01.scan tile 8 4104 = true := by decide +kernel
private theorem slice04112 : BD01.scan tile 8 4112 = true := by decide +kernel
private theorem slice04120 : BD01.scan tile 8 4120 = true := by decide +kernel
private theorem slice04128 : BD01.scan tile 8 4128 = true := by decide +kernel
private theorem slice04136 : BD01.scan tile 8 4136 = true := by decide +kernel
private theorem slice04144 : BD01.scan tile 8 4144 = true := by decide +kernel
private theorem slice04152 : BD01.scan tile 8 4152 = true := by decide +kernel

theorem checkOwnerGrid04096 : BD01.scan tile 64 4096 = true :=
  (@BD01.combine tile 32 32 4096 (@BD01.combine tile 16 16 4096 (@BD01.combine tile 8 8 4096 slice04096 slice04104) (@BD01.combine tile 8 8 4112 slice04112 slice04120)) (@BD01.combine tile 16 16 4128 (@BD01.combine tile 8 8 4128 slice04128 slice04136) (@BD01.combine tile 8 8 4144 slice04144 slice04152)))

end BinaryDeletion.BD05
