module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice06400 : BD01.scan tile 8 6400 = true := by decide +kernel
private theorem slice06408 : BD01.scan tile 8 6408 = true := by decide +kernel
private theorem slice06416 : BD01.scan tile 8 6416 = true := by decide +kernel
private theorem slice06424 : BD01.scan tile 8 6424 = true := by decide +kernel
private theorem slice06432 : BD01.scan tile 8 6432 = true := by decide +kernel
private theorem slice06440 : BD01.scan tile 8 6440 = true := by decide +kernel
private theorem slice06448 : BD01.scan tile 8 6448 = true := by decide +kernel
private theorem slice06456 : BD01.scan tile 8 6456 = true := by decide +kernel

theorem checkOwnerGrid06400 : BD01.scan tile 64 6400 = true :=
  (@BD01.combine tile 32 32 6400 (@BD01.combine tile 16 16 6400 (@BD01.combine tile 8 8 6400 slice06400 slice06408) (@BD01.combine tile 8 8 6416 slice06416 slice06424)) (@BD01.combine tile 16 16 6432 (@BD01.combine tile 8 8 6432 slice06432 slice06440) (@BD01.combine tile 8 8 6448 slice06448 slice06456)))

end BinaryDeletion.BD05
