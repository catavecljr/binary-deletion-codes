module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice00960 : BD01.scan tile 8 960 = true := by decide +kernel
private theorem slice00968 : BD01.scan tile 8 968 = true := by decide +kernel
private theorem slice00976 : BD01.scan tile 8 976 = true := by decide +kernel
private theorem slice00984 : BD01.scan tile 8 984 = true := by decide +kernel
private theorem slice00992 : BD01.scan tile 8 992 = true := by decide +kernel
private theorem slice01000 : BD01.scan tile 8 1000 = true := by decide +kernel
private theorem slice01008 : BD01.scan tile 8 1008 = true := by decide +kernel
private theorem slice01016 : BD01.scan tile 8 1016 = true := by decide +kernel

theorem checkOwnerGrid00960 : BD01.scan tile 64 960 = true :=
  (@BD01.combine tile 32 32 960 (@BD01.combine tile 16 16 960 (@BD01.combine tile 8 8 960 slice00960 slice00968) (@BD01.combine tile 8 8 976 slice00976 slice00984)) (@BD01.combine tile 16 16 992 (@BD01.combine tile 8 8 992 slice00992 slice01000) (@BD01.combine tile 8 8 1008 slice01008 slice01016)))

end BinaryDeletion.BD05
