module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice06848 : BD01.scan tile 8 6848 = true := by decide +kernel
private theorem slice06856 : BD01.scan tile 8 6856 = true := by decide +kernel
private theorem slice06864 : BD01.scan tile 8 6864 = true := by decide +kernel
private theorem slice06872 : BD01.scan tile 8 6872 = true := by decide +kernel
private theorem slice06880 : BD01.scan tile 8 6880 = true := by decide +kernel
private theorem slice06888 : BD01.scan tile 8 6888 = true := by decide +kernel
private theorem slice06896 : BD01.scan tile 8 6896 = true := by decide +kernel
private theorem slice06904 : BD01.scan tile 8 6904 = true := by decide +kernel

theorem checkOwnerGrid06848 : BD01.scan tile 64 6848 = true :=
  (@BD01.combine tile 32 32 6848 (@BD01.combine tile 16 16 6848 (@BD01.combine tile 8 8 6848 slice06848 slice06856) (@BD01.combine tile 8 8 6864 slice06864 slice06872)) (@BD01.combine tile 16 16 6880 (@BD01.combine tile 8 8 6880 slice06880 slice06888) (@BD01.combine tile 8 8 6896 slice06896 slice06904)))

end BinaryDeletion.BD05
