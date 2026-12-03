module

public import BinaryDeletionFormalization.BD03Grid

public section
namespace BinaryDeletion.BD03

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice00832 : BD01.scan tile 8 832 = true := by decide +kernel
private theorem slice00840 : BD01.scan tile 8 840 = true := by decide +kernel
private theorem slice00848 : BD01.scan tile 8 848 = true := by decide +kernel
private theorem slice00856 : BD01.scan tile 8 856 = true := by decide +kernel
private theorem slice00864 : BD01.scan tile 8 864 = true := by decide +kernel
private theorem slice00872 : BD01.scan tile 8 872 = true := by decide +kernel
private theorem slice00880 : BD01.scan tile 8 880 = true := by decide +kernel
private theorem slice00888 : BD01.scan tile 8 888 = true := by decide +kernel

theorem checkOwnerGrid00832 : BD01.scan tile 64 832 = true :=
  (@BD01.combine tile 32 32 832 (@BD01.combine tile 16 16 832 (@BD01.combine tile 8 8 832 slice00832 slice00840) (@BD01.combine tile 8 8 848 slice00848 slice00856)) (@BD01.combine tile 16 16 864 (@BD01.combine tile 8 8 864 slice00864 slice00872) (@BD01.combine tile 8 8 880 slice00880 slice00888)))

end BinaryDeletion.BD03
