module

public import BinaryDeletionFormalization.BD03Grid

public section
namespace BinaryDeletion.BD03

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice00576 : BD01.scan tile 8 576 = true := by decide +kernel
private theorem slice00584 : BD01.scan tile 8 584 = true := by decide +kernel
private theorem slice00592 : BD01.scan tile 8 592 = true := by decide +kernel
private theorem slice00600 : BD01.scan tile 8 600 = true := by decide +kernel
private theorem slice00608 : BD01.scan tile 8 608 = true := by decide +kernel
private theorem slice00616 : BD01.scan tile 8 616 = true := by decide +kernel
private theorem slice00624 : BD01.scan tile 8 624 = true := by decide +kernel
private theorem slice00632 : BD01.scan tile 8 632 = true := by decide +kernel

theorem checkOwnerGrid00576 : BD01.scan tile 64 576 = true :=
  (@BD01.combine tile 32 32 576 (@BD01.combine tile 16 16 576 (@BD01.combine tile 8 8 576 slice00576 slice00584) (@BD01.combine tile 8 8 592 slice00592 slice00600)) (@BD01.combine tile 16 16 608 (@BD01.combine tile 8 8 608 slice00608 slice00616) (@BD01.combine tile 8 8 624 slice00624 slice00632)))

end BinaryDeletion.BD03
