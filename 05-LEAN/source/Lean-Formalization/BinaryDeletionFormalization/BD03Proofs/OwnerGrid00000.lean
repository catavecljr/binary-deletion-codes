module

public import BinaryDeletionFormalization.BD03Grid

public section
namespace BinaryDeletion.BD03

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice00000 : BD01.scan tile 8 0 = true := by decide +kernel
private theorem slice00008 : BD01.scan tile 8 8 = true := by decide +kernel
private theorem slice00016 : BD01.scan tile 8 16 = true := by decide +kernel
private theorem slice00024 : BD01.scan tile 8 24 = true := by decide +kernel
private theorem slice00032 : BD01.scan tile 8 32 = true := by decide +kernel
private theorem slice00040 : BD01.scan tile 8 40 = true := by decide +kernel
private theorem slice00048 : BD01.scan tile 8 48 = true := by decide +kernel
private theorem slice00056 : BD01.scan tile 8 56 = true := by decide +kernel

theorem checkOwnerGrid00000 : BD01.scan tile 64 0 = true :=
  (@BD01.combine tile 32 32 0 (@BD01.combine tile 16 16 0 (@BD01.combine tile 8 8 0 slice00000 slice00008) (@BD01.combine tile 8 8 16 slice00016 slice00024)) (@BD01.combine tile 16 16 32 (@BD01.combine tile 8 8 32 slice00032 slice00040) (@BD01.combine tile 8 8 48 slice00048 slice00056)))

end BinaryDeletion.BD03
