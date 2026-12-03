module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice07872 : BD01.scan tile 8 7872 = true := by decide +kernel
private theorem slice07880 : BD01.scan tile 8 7880 = true := by decide +kernel
private theorem slice07888 : BD01.scan tile 8 7888 = true := by decide +kernel
private theorem slice07896 : BD01.scan tile 8 7896 = true := by decide +kernel
private theorem slice07904 : BD01.scan tile 8 7904 = true := by decide +kernel
private theorem slice07912 : BD01.scan tile 8 7912 = true := by decide +kernel
private theorem slice07920 : BD01.scan tile 8 7920 = true := by decide +kernel
private theorem slice07928 : BD01.scan tile 8 7928 = true := by decide +kernel

theorem checkOwnerGrid07872 : BD01.scan tile 64 7872 = true :=
  (@BD01.combine tile 32 32 7872 (@BD01.combine tile 16 16 7872 (@BD01.combine tile 8 8 7872 slice07872 slice07880) (@BD01.combine tile 8 8 7888 slice07888 slice07896)) (@BD01.combine tile 16 16 7904 (@BD01.combine tile 8 8 7904 slice07904 slice07912) (@BD01.combine tile 8 8 7920 slice07920 slice07928)))

end BinaryDeletion.BD05
