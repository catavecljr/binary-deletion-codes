module

public import BinaryDeletionFormalization.BD03Grid

public section
namespace BinaryDeletion.BD03

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice00512 : BD01.scan tile 8 512 = true := by decide +kernel
private theorem slice00520 : BD01.scan tile 8 520 = true := by decide +kernel
private theorem slice00528 : BD01.scan tile 8 528 = true := by decide +kernel
private theorem slice00536 : BD01.scan tile 8 536 = true := by decide +kernel
private theorem slice00544 : BD01.scan tile 8 544 = true := by decide +kernel
private theorem slice00552 : BD01.scan tile 8 552 = true := by decide +kernel
private theorem slice00560 : BD01.scan tile 8 560 = true := by decide +kernel
private theorem slice00568 : BD01.scan tile 8 568 = true := by decide +kernel

theorem checkOwnerGrid00512 : BD01.scan tile 64 512 = true :=
  (@BD01.combine tile 32 32 512 (@BD01.combine tile 16 16 512 (@BD01.combine tile 8 8 512 slice00512 slice00520) (@BD01.combine tile 8 8 528 slice00528 slice00536)) (@BD01.combine tile 16 16 544 (@BD01.combine tile 8 8 544 slice00544 slice00552) (@BD01.combine tile 8 8 560 slice00560 slice00568)))

end BinaryDeletion.BD03
