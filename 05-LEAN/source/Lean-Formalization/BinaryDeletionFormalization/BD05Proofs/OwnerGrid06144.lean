module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice06144 : BD01.scan tile 8 6144 = true := by decide +kernel
private theorem slice06152 : BD01.scan tile 8 6152 = true := by decide +kernel
private theorem slice06160 : BD01.scan tile 8 6160 = true := by decide +kernel
private theorem slice06168 : BD01.scan tile 8 6168 = true := by decide +kernel
private theorem slice06176 : BD01.scan tile 8 6176 = true := by decide +kernel
private theorem slice06184 : BD01.scan tile 8 6184 = true := by decide +kernel
private theorem slice06192 : BD01.scan tile 8 6192 = true := by decide +kernel
private theorem slice06200 : BD01.scan tile 8 6200 = true := by decide +kernel

theorem checkOwnerGrid06144 : BD01.scan tile 64 6144 = true :=
  (@BD01.combine tile 32 32 6144 (@BD01.combine tile 16 16 6144 (@BD01.combine tile 8 8 6144 slice06144 slice06152) (@BD01.combine tile 8 8 6160 slice06160 slice06168)) (@BD01.combine tile 16 16 6176 (@BD01.combine tile 8 8 6176 slice06176 slice06184) (@BD01.combine tile 8 8 6192 slice06192 slice06200)))

end BinaryDeletion.BD05
