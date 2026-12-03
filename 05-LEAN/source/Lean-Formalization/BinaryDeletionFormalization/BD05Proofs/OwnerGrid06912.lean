module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice06912 : BD01.scan tile 8 6912 = true := by decide +kernel
private theorem slice06920 : BD01.scan tile 8 6920 = true := by decide +kernel
private theorem slice06928 : BD01.scan tile 8 6928 = true := by decide +kernel
private theorem slice06936 : BD01.scan tile 8 6936 = true := by decide +kernel
private theorem slice06944 : BD01.scan tile 8 6944 = true := by decide +kernel
private theorem slice06952 : BD01.scan tile 8 6952 = true := by decide +kernel
private theorem slice06960 : BD01.scan tile 8 6960 = true := by decide +kernel
private theorem slice06968 : BD01.scan tile 8 6968 = true := by decide +kernel

theorem checkOwnerGrid06912 : BD01.scan tile 64 6912 = true :=
  (@BD01.combine tile 32 32 6912 (@BD01.combine tile 16 16 6912 (@BD01.combine tile 8 8 6912 slice06912 slice06920) (@BD01.combine tile 8 8 6928 slice06928 slice06936)) (@BD01.combine tile 16 16 6944 (@BD01.combine tile 8 8 6944 slice06944 slice06952) (@BD01.combine tile 8 8 6960 slice06960 slice06968)))

end BinaryDeletion.BD05
