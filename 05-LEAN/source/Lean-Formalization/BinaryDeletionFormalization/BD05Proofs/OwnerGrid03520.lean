module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice03520 : BD01.scan tile 8 3520 = true := by decide +kernel
private theorem slice03528 : BD01.scan tile 8 3528 = true := by decide +kernel
private theorem slice03536 : BD01.scan tile 8 3536 = true := by decide +kernel
private theorem slice03544 : BD01.scan tile 8 3544 = true := by decide +kernel
private theorem slice03552 : BD01.scan tile 8 3552 = true := by decide +kernel
private theorem slice03560 : BD01.scan tile 8 3560 = true := by decide +kernel
private theorem slice03568 : BD01.scan tile 8 3568 = true := by decide +kernel
private theorem slice03576 : BD01.scan tile 8 3576 = true := by decide +kernel

theorem checkOwnerGrid03520 : BD01.scan tile 64 3520 = true :=
  (@BD01.combine tile 32 32 3520 (@BD01.combine tile 16 16 3520 (@BD01.combine tile 8 8 3520 slice03520 slice03528) (@BD01.combine tile 8 8 3536 slice03536 slice03544)) (@BD01.combine tile 16 16 3552 (@BD01.combine tile 8 8 3552 slice03552 slice03560) (@BD01.combine tile 8 8 3568 slice03568 slice03576)))

end BinaryDeletion.BD05
