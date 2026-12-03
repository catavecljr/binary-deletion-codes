module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice01088 : BD01.scan tile 8 1088 = true := by decide +kernel
private theorem slice01096 : BD01.scan tile 8 1096 = true := by decide +kernel
private theorem slice01104 : BD01.scan tile 8 1104 = true := by decide +kernel
private theorem slice01112 : BD01.scan tile 8 1112 = true := by decide +kernel
private theorem slice01120 : BD01.scan tile 8 1120 = true := by decide +kernel
private theorem slice01128 : BD01.scan tile 8 1128 = true := by decide +kernel
private theorem slice01136 : BD01.scan tile 8 1136 = true := by decide +kernel
private theorem slice01144 : BD01.scan tile 8 1144 = true := by decide +kernel

theorem checkOwnerGrid01088 : BD01.scan tile 64 1088 = true :=
  (@BD01.combine tile 32 32 1088 (@BD01.combine tile 16 16 1088 (@BD01.combine tile 8 8 1088 slice01088 slice01096) (@BD01.combine tile 8 8 1104 slice01104 slice01112)) (@BD01.combine tile 16 16 1120 (@BD01.combine tile 8 8 1120 slice01120 slice01128) (@BD01.combine tile 8 8 1136 slice01136 slice01144)))

end BinaryDeletion.BD05
