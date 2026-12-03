module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice02752 : BD01.scan tile 8 2752 = true := by decide +kernel
private theorem slice02760 : BD01.scan tile 8 2760 = true := by decide +kernel
private theorem slice02768 : BD01.scan tile 8 2768 = true := by decide +kernel
private theorem slice02776 : BD01.scan tile 8 2776 = true := by decide +kernel
private theorem slice02784 : BD01.scan tile 8 2784 = true := by decide +kernel
private theorem slice02792 : BD01.scan tile 8 2792 = true := by decide +kernel
private theorem slice02800 : BD01.scan tile 8 2800 = true := by decide +kernel
private theorem slice02808 : BD01.scan tile 8 2808 = true := by decide +kernel

theorem checkOwnerGrid02752 : BD01.scan tile 64 2752 = true :=
  (@BD01.combine tile 32 32 2752 (@BD01.combine tile 16 16 2752 (@BD01.combine tile 8 8 2752 slice02752 slice02760) (@BD01.combine tile 8 8 2768 slice02768 slice02776)) (@BD01.combine tile 16 16 2784 (@BD01.combine tile 8 8 2784 slice02784 slice02792) (@BD01.combine tile 8 8 2800 slice02800 slice02808)))

end BinaryDeletion.BD05
