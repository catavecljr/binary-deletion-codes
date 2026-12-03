module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice04544 : BD01.scan tile 8 4544 = true := by decide +kernel
private theorem slice04552 : BD01.scan tile 8 4552 = true := by decide +kernel
private theorem slice04560 : BD01.scan tile 8 4560 = true := by decide +kernel
private theorem slice04568 : BD01.scan tile 8 4568 = true := by decide +kernel
private theorem slice04576 : BD01.scan tile 8 4576 = true := by decide +kernel
private theorem slice04584 : BD01.scan tile 8 4584 = true := by decide +kernel
private theorem slice04592 : BD01.scan tile 8 4592 = true := by decide +kernel
private theorem slice04600 : BD01.scan tile 8 4600 = true := by decide +kernel

theorem checkOwnerGrid04544 : BD01.scan tile 64 4544 = true :=
  (@BD01.combine tile 32 32 4544 (@BD01.combine tile 16 16 4544 (@BD01.combine tile 8 8 4544 slice04544 slice04552) (@BD01.combine tile 8 8 4560 slice04560 slice04568)) (@BD01.combine tile 16 16 4576 (@BD01.combine tile 8 8 4576 slice04576 slice04584) (@BD01.combine tile 8 8 4592 slice04592 slice04600)))

end BinaryDeletion.BD05
