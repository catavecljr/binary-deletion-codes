module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice06976 : BD01.scan tile 8 6976 = true := by decide +kernel
private theorem slice06984 : BD01.scan tile 8 6984 = true := by decide +kernel
private theorem slice06992 : BD01.scan tile 8 6992 = true := by decide +kernel
private theorem slice07000 : BD01.scan tile 8 7000 = true := by decide +kernel
private theorem slice07008 : BD01.scan tile 8 7008 = true := by decide +kernel
private theorem slice07016 : BD01.scan tile 8 7016 = true := by decide +kernel
private theorem slice07024 : BD01.scan tile 8 7024 = true := by decide +kernel
private theorem slice07032 : BD01.scan tile 8 7032 = true := by decide +kernel

theorem checkOwnerGrid06976 : BD01.scan tile 64 6976 = true :=
  (@BD01.combine tile 32 32 6976 (@BD01.combine tile 16 16 6976 (@BD01.combine tile 8 8 6976 slice06976 slice06984) (@BD01.combine tile 8 8 6992 slice06992 slice07000)) (@BD01.combine tile 16 16 7008 (@BD01.combine tile 8 8 7008 slice07008 slice07016) (@BD01.combine tile 8 8 7024 slice07024 slice07032)))

end BinaryDeletion.BD05
