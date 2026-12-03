module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice01152 : BD01.scan tile 8 1152 = true := by decide +kernel
private theorem slice01160 : BD01.scan tile 8 1160 = true := by decide +kernel
private theorem slice01168 : BD01.scan tile 8 1168 = true := by decide +kernel
private theorem slice01176 : BD01.scan tile 8 1176 = true := by decide +kernel
private theorem slice01184 : BD01.scan tile 8 1184 = true := by decide +kernel
private theorem slice01192 : BD01.scan tile 8 1192 = true := by decide +kernel
private theorem slice01200 : BD01.scan tile 8 1200 = true := by decide +kernel
private theorem slice01208 : BD01.scan tile 8 1208 = true := by decide +kernel

theorem checkOwnerGrid01152 : BD01.scan tile 64 1152 = true :=
  (@BD01.combine tile 32 32 1152 (@BD01.combine tile 16 16 1152 (@BD01.combine tile 8 8 1152 slice01152 slice01160) (@BD01.combine tile 8 8 1168 slice01168 slice01176)) (@BD01.combine tile 16 16 1184 (@BD01.combine tile 8 8 1184 slice01184 slice01192) (@BD01.combine tile 8 8 1200 slice01200 slice01208)))

end BinaryDeletion.BD05
