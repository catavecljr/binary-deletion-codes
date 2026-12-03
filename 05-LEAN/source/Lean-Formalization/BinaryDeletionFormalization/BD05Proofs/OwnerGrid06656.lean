module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice06656 : BD01.scan tile 8 6656 = true := by decide +kernel
private theorem slice06664 : BD01.scan tile 8 6664 = true := by decide +kernel
private theorem slice06672 : BD01.scan tile 8 6672 = true := by decide +kernel
private theorem slice06680 : BD01.scan tile 8 6680 = true := by decide +kernel
private theorem slice06688 : BD01.scan tile 8 6688 = true := by decide +kernel
private theorem slice06696 : BD01.scan tile 8 6696 = true := by decide +kernel
private theorem slice06704 : BD01.scan tile 8 6704 = true := by decide +kernel
private theorem slice06712 : BD01.scan tile 8 6712 = true := by decide +kernel

theorem checkOwnerGrid06656 : BD01.scan tile 64 6656 = true :=
  (@BD01.combine tile 32 32 6656 (@BD01.combine tile 16 16 6656 (@BD01.combine tile 8 8 6656 slice06656 slice06664) (@BD01.combine tile 8 8 6672 slice06672 slice06680)) (@BD01.combine tile 16 16 6688 (@BD01.combine tile 8 8 6688 slice06688 slice06696) (@BD01.combine tile 8 8 6704 slice06704 slice06712)))

end BinaryDeletion.BD05
