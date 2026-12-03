module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice02624 : BD01.scan tile 8 2624 = true := by decide +kernel
private theorem slice02632 : BD01.scan tile 8 2632 = true := by decide +kernel
private theorem slice02640 : BD01.scan tile 8 2640 = true := by decide +kernel
private theorem slice02648 : BD01.scan tile 8 2648 = true := by decide +kernel
private theorem slice02656 : BD01.scan tile 8 2656 = true := by decide +kernel
private theorem slice02664 : BD01.scan tile 8 2664 = true := by decide +kernel
private theorem slice02672 : BD01.scan tile 8 2672 = true := by decide +kernel
private theorem slice02680 : BD01.scan tile 8 2680 = true := by decide +kernel

theorem checkOwnerGrid02624 : BD01.scan tile 64 2624 = true :=
  (@BD01.combine tile 32 32 2624 (@BD01.combine tile 16 16 2624 (@BD01.combine tile 8 8 2624 slice02624 slice02632) (@BD01.combine tile 8 8 2640 slice02640 slice02648)) (@BD01.combine tile 16 16 2656 (@BD01.combine tile 8 8 2656 slice02656 slice02664) (@BD01.combine tile 8 8 2672 slice02672 slice02680)))

end BinaryDeletion.BD05
