module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice02688 : BD01.scan tile 8 2688 = true := by decide +kernel
private theorem slice02696 : BD01.scan tile 8 2696 = true := by decide +kernel
private theorem slice02704 : BD01.scan tile 8 2704 = true := by decide +kernel
private theorem slice02712 : BD01.scan tile 8 2712 = true := by decide +kernel
private theorem slice02720 : BD01.scan tile 8 2720 = true := by decide +kernel
private theorem slice02728 : BD01.scan tile 8 2728 = true := by decide +kernel
private theorem slice02736 : BD01.scan tile 8 2736 = true := by decide +kernel
private theorem slice02744 : BD01.scan tile 8 2744 = true := by decide +kernel

theorem checkOwnerGrid02688 : BD01.scan tile 64 2688 = true :=
  (@BD01.combine tile 32 32 2688 (@BD01.combine tile 16 16 2688 (@BD01.combine tile 8 8 2688 slice02688 slice02696) (@BD01.combine tile 8 8 2704 slice02704 slice02712)) (@BD01.combine tile 16 16 2720 (@BD01.combine tile 8 8 2720 slice02720 slice02728) (@BD01.combine tile 8 8 2736 slice02736 slice02744)))

end BinaryDeletion.BD05
