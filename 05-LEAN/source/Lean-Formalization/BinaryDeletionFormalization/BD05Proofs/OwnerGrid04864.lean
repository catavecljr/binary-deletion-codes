module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice04864 : BD01.scan tile 8 4864 = true := by decide +kernel
private theorem slice04872 : BD01.scan tile 8 4872 = true := by decide +kernel
private theorem slice04880 : BD01.scan tile 8 4880 = true := by decide +kernel
private theorem slice04888 : BD01.scan tile 8 4888 = true := by decide +kernel
private theorem slice04896 : BD01.scan tile 8 4896 = true := by decide +kernel
private theorem slice04904 : BD01.scan tile 8 4904 = true := by decide +kernel
private theorem slice04912 : BD01.scan tile 8 4912 = true := by decide +kernel
private theorem slice04920 : BD01.scan tile 8 4920 = true := by decide +kernel

theorem checkOwnerGrid04864 : BD01.scan tile 64 4864 = true :=
  (@BD01.combine tile 32 32 4864 (@BD01.combine tile 16 16 4864 (@BD01.combine tile 8 8 4864 slice04864 slice04872) (@BD01.combine tile 8 8 4880 slice04880 slice04888)) (@BD01.combine tile 16 16 4896 (@BD01.combine tile 8 8 4896 slice04896 slice04904) (@BD01.combine tile 8 8 4912 slice04912 slice04920)))

end BinaryDeletion.BD05
