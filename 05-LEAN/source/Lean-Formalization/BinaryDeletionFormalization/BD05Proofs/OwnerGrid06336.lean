module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice06336 : BD01.scan tile 8 6336 = true := by decide +kernel
private theorem slice06344 : BD01.scan tile 8 6344 = true := by decide +kernel
private theorem slice06352 : BD01.scan tile 8 6352 = true := by decide +kernel
private theorem slice06360 : BD01.scan tile 8 6360 = true := by decide +kernel
private theorem slice06368 : BD01.scan tile 8 6368 = true := by decide +kernel
private theorem slice06376 : BD01.scan tile 8 6376 = true := by decide +kernel
private theorem slice06384 : BD01.scan tile 8 6384 = true := by decide +kernel
private theorem slice06392 : BD01.scan tile 8 6392 = true := by decide +kernel

theorem checkOwnerGrid06336 : BD01.scan tile 64 6336 = true :=
  (@BD01.combine tile 32 32 6336 (@BD01.combine tile 16 16 6336 (@BD01.combine tile 8 8 6336 slice06336 slice06344) (@BD01.combine tile 8 8 6352 slice06352 slice06360)) (@BD01.combine tile 16 16 6368 (@BD01.combine tile 8 8 6368 slice06368 slice06376) (@BD01.combine tile 8 8 6384 slice06384 slice06392)))

end BinaryDeletion.BD05
