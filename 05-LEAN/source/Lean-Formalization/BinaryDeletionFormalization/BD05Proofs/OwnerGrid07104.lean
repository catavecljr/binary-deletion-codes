module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice07104 : BD01.scan tile 8 7104 = true := by decide +kernel
private theorem slice07112 : BD01.scan tile 8 7112 = true := by decide +kernel
private theorem slice07120 : BD01.scan tile 8 7120 = true := by decide +kernel
private theorem slice07128 : BD01.scan tile 8 7128 = true := by decide +kernel
private theorem slice07136 : BD01.scan tile 8 7136 = true := by decide +kernel
private theorem slice07144 : BD01.scan tile 8 7144 = true := by decide +kernel
private theorem slice07152 : BD01.scan tile 8 7152 = true := by decide +kernel
private theorem slice07160 : BD01.scan tile 8 7160 = true := by decide +kernel

theorem checkOwnerGrid07104 : BD01.scan tile 64 7104 = true :=
  (@BD01.combine tile 32 32 7104 (@BD01.combine tile 16 16 7104 (@BD01.combine tile 8 8 7104 slice07104 slice07112) (@BD01.combine tile 8 8 7120 slice07120 slice07128)) (@BD01.combine tile 16 16 7136 (@BD01.combine tile 8 8 7136 slice07136 slice07144) (@BD01.combine tile 8 8 7152 slice07152 slice07160)))

end BinaryDeletion.BD05
