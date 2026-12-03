module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice01920 : BD01.scan tile 8 1920 = true := by decide +kernel
private theorem slice01928 : BD01.scan tile 8 1928 = true := by decide +kernel
private theorem slice01936 : BD01.scan tile 8 1936 = true := by decide +kernel
private theorem slice01944 : BD01.scan tile 8 1944 = true := by decide +kernel
private theorem slice01952 : BD01.scan tile 8 1952 = true := by decide +kernel
private theorem slice01960 : BD01.scan tile 8 1960 = true := by decide +kernel
private theorem slice01968 : BD01.scan tile 8 1968 = true := by decide +kernel
private theorem slice01976 : BD01.scan tile 8 1976 = true := by decide +kernel

theorem checkOwnerGrid01920 : BD01.scan tile 64 1920 = true :=
  (@BD01.combine tile 32 32 1920 (@BD01.combine tile 16 16 1920 (@BD01.combine tile 8 8 1920 slice01920 slice01928) (@BD01.combine tile 8 8 1936 slice01936 slice01944)) (@BD01.combine tile 16 16 1952 (@BD01.combine tile 8 8 1952 slice01952 slice01960) (@BD01.combine tile 8 8 1968 slice01968 slice01976)))

end BinaryDeletion.BD05
