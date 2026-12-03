module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice06016 : BD01.scan tile 8 6016 = true := by decide +kernel
private theorem slice06024 : BD01.scan tile 8 6024 = true := by decide +kernel
private theorem slice06032 : BD01.scan tile 8 6032 = true := by decide +kernel
private theorem slice06040 : BD01.scan tile 8 6040 = true := by decide +kernel
private theorem slice06048 : BD01.scan tile 8 6048 = true := by decide +kernel
private theorem slice06056 : BD01.scan tile 8 6056 = true := by decide +kernel
private theorem slice06064 : BD01.scan tile 8 6064 = true := by decide +kernel
private theorem slice06072 : BD01.scan tile 8 6072 = true := by decide +kernel

theorem checkOwnerGrid06016 : BD01.scan tile 64 6016 = true :=
  (@BD01.combine tile 32 32 6016 (@BD01.combine tile 16 16 6016 (@BD01.combine tile 8 8 6016 slice06016 slice06024) (@BD01.combine tile 8 8 6032 slice06032 slice06040)) (@BD01.combine tile 16 16 6048 (@BD01.combine tile 8 8 6048 slice06048 slice06056) (@BD01.combine tile 8 8 6064 slice06064 slice06072)))

end BinaryDeletion.BD05
