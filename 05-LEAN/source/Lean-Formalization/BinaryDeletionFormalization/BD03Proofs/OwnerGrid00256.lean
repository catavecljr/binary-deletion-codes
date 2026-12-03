module

public import BinaryDeletionFormalization.BD03Grid

public section
namespace BinaryDeletion.BD03

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice00256 : BD01.scan tile 8 256 = true := by decide +kernel
private theorem slice00264 : BD01.scan tile 8 264 = true := by decide +kernel
private theorem slice00272 : BD01.scan tile 8 272 = true := by decide +kernel
private theorem slice00280 : BD01.scan tile 8 280 = true := by decide +kernel
private theorem slice00288 : BD01.scan tile 8 288 = true := by decide +kernel
private theorem slice00296 : BD01.scan tile 8 296 = true := by decide +kernel
private theorem slice00304 : BD01.scan tile 8 304 = true := by decide +kernel
private theorem slice00312 : BD01.scan tile 8 312 = true := by decide +kernel

theorem checkOwnerGrid00256 : BD01.scan tile 64 256 = true :=
  (@BD01.combine tile 32 32 256 (@BD01.combine tile 16 16 256 (@BD01.combine tile 8 8 256 slice00256 slice00264) (@BD01.combine tile 8 8 272 slice00272 slice00280)) (@BD01.combine tile 16 16 288 (@BD01.combine tile 8 8 288 slice00288 slice00296) (@BD01.combine tile 8 8 304 slice00304 slice00312)))

end BinaryDeletion.BD03
