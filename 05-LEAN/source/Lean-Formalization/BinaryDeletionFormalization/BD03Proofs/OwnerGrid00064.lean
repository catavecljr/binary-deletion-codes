module

public import BinaryDeletionFormalization.BD03Grid

public section
namespace BinaryDeletion.BD03

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice00064 : BD01.scan tile 8 64 = true := by decide +kernel
private theorem slice00072 : BD01.scan tile 8 72 = true := by decide +kernel
private theorem slice00080 : BD01.scan tile 8 80 = true := by decide +kernel
private theorem slice00088 : BD01.scan tile 8 88 = true := by decide +kernel
private theorem slice00096 : BD01.scan tile 8 96 = true := by decide +kernel
private theorem slice00104 : BD01.scan tile 8 104 = true := by decide +kernel
private theorem slice00112 : BD01.scan tile 8 112 = true := by decide +kernel
private theorem slice00120 : BD01.scan tile 8 120 = true := by decide +kernel

theorem checkOwnerGrid00064 : BD01.scan tile 64 64 = true :=
  (@BD01.combine tile 32 32 64 (@BD01.combine tile 16 16 64 (@BD01.combine tile 8 8 64 slice00064 slice00072) (@BD01.combine tile 8 8 80 slice00080 slice00088)) (@BD01.combine tile 16 16 96 (@BD01.combine tile 8 8 96 slice00096 slice00104) (@BD01.combine tile 8 8 112 slice00112 slice00120)))

end BinaryDeletion.BD03
