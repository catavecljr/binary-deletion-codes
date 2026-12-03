module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice02816 : BD01.scan tile 8 2816 = true := by decide +kernel
private theorem slice02824 : BD01.scan tile 8 2824 = true := by decide +kernel
private theorem slice02832 : BD01.scan tile 8 2832 = true := by decide +kernel
private theorem slice02840 : BD01.scan tile 8 2840 = true := by decide +kernel
private theorem slice02848 : BD01.scan tile 8 2848 = true := by decide +kernel
private theorem slice02856 : BD01.scan tile 8 2856 = true := by decide +kernel
private theorem slice02864 : BD01.scan tile 8 2864 = true := by decide +kernel
private theorem slice02872 : BD01.scan tile 8 2872 = true := by decide +kernel

theorem checkOwnerGrid02816 : BD01.scan tile 64 2816 = true :=
  (@BD01.combine tile 32 32 2816 (@BD01.combine tile 16 16 2816 (@BD01.combine tile 8 8 2816 slice02816 slice02824) (@BD01.combine tile 8 8 2832 slice02832 slice02840)) (@BD01.combine tile 16 16 2848 (@BD01.combine tile 8 8 2848 slice02848 slice02856) (@BD01.combine tile 8 8 2864 slice02864 slice02872)))

end BinaryDeletion.BD05
