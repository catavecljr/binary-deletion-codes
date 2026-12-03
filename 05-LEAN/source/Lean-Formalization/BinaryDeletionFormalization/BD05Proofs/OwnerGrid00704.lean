module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice00704 : BD01.scan tile 8 704 = true := by decide +kernel
private theorem slice00712 : BD01.scan tile 8 712 = true := by decide +kernel
private theorem slice00720 : BD01.scan tile 8 720 = true := by decide +kernel
private theorem slice00728 : BD01.scan tile 8 728 = true := by decide +kernel
private theorem slice00736 : BD01.scan tile 8 736 = true := by decide +kernel
private theorem slice00744 : BD01.scan tile 8 744 = true := by decide +kernel
private theorem slice00752 : BD01.scan tile 8 752 = true := by decide +kernel
private theorem slice00760 : BD01.scan tile 8 760 = true := by decide +kernel

theorem checkOwnerGrid00704 : BD01.scan tile 64 704 = true :=
  (@BD01.combine tile 32 32 704 (@BD01.combine tile 16 16 704 (@BD01.combine tile 8 8 704 slice00704 slice00712) (@BD01.combine tile 8 8 720 slice00720 slice00728)) (@BD01.combine tile 16 16 736 (@BD01.combine tile 8 8 736 slice00736 slice00744) (@BD01.combine tile 8 8 752 slice00752 slice00760)))

end BinaryDeletion.BD05
