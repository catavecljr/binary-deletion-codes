module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice06208 : BD01.scan tile 8 6208 = true := by decide +kernel
private theorem slice06216 : BD01.scan tile 8 6216 = true := by decide +kernel
private theorem slice06224 : BD01.scan tile 8 6224 = true := by decide +kernel
private theorem slice06232 : BD01.scan tile 8 6232 = true := by decide +kernel
private theorem slice06240 : BD01.scan tile 8 6240 = true := by decide +kernel
private theorem slice06248 : BD01.scan tile 8 6248 = true := by decide +kernel
private theorem slice06256 : BD01.scan tile 8 6256 = true := by decide +kernel
private theorem slice06264 : BD01.scan tile 8 6264 = true := by decide +kernel

theorem checkOwnerGrid06208 : BD01.scan tile 64 6208 = true :=
  (@BD01.combine tile 32 32 6208 (@BD01.combine tile 16 16 6208 (@BD01.combine tile 8 8 6208 slice06208 slice06216) (@BD01.combine tile 8 8 6224 slice06224 slice06232)) (@BD01.combine tile 16 16 6240 (@BD01.combine tile 8 8 6240 slice06240 slice06248) (@BD01.combine tile 8 8 6256 slice06256 slice06264)))

end BinaryDeletion.BD05
