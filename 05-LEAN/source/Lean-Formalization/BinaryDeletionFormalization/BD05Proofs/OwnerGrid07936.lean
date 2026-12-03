module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice07936 : BD01.scan tile 8 7936 = true := by decide +kernel
private theorem slice07944 : BD01.scan tile 8 7944 = true := by decide +kernel
private theorem slice07952 : BD01.scan tile 8 7952 = true := by decide +kernel
private theorem slice07960 : BD01.scan tile 8 7960 = true := by decide +kernel
private theorem slice07968 : BD01.scan tile 8 7968 = true := by decide +kernel
private theorem slice07976 : BD01.scan tile 8 7976 = true := by decide +kernel
private theorem slice07984 : BD01.scan tile 8 7984 = true := by decide +kernel
private theorem slice07992 : BD01.scan tile 8 7992 = true := by decide +kernel

theorem checkOwnerGrid07936 : BD01.scan tile 64 7936 = true :=
  (@BD01.combine tile 32 32 7936 (@BD01.combine tile 16 16 7936 (@BD01.combine tile 8 8 7936 slice07936 slice07944) (@BD01.combine tile 8 8 7952 slice07952 slice07960)) (@BD01.combine tile 16 16 7968 (@BD01.combine tile 8 8 7968 slice07968 slice07976) (@BD01.combine tile 8 8 7984 slice07984 slice07992)))

end BinaryDeletion.BD05
