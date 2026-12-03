module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice03136 : BD01.scan tile 8 3136 = true := by decide +kernel
private theorem slice03144 : BD01.scan tile 8 3144 = true := by decide +kernel
private theorem slice03152 : BD01.scan tile 8 3152 = true := by decide +kernel
private theorem slice03160 : BD01.scan tile 8 3160 = true := by decide +kernel
private theorem slice03168 : BD01.scan tile 8 3168 = true := by decide +kernel
private theorem slice03176 : BD01.scan tile 8 3176 = true := by decide +kernel
private theorem slice03184 : BD01.scan tile 8 3184 = true := by decide +kernel
private theorem slice03192 : BD01.scan tile 8 3192 = true := by decide +kernel

theorem checkOwnerGrid03136 : BD01.scan tile 64 3136 = true :=
  (@BD01.combine tile 32 32 3136 (@BD01.combine tile 16 16 3136 (@BD01.combine tile 8 8 3136 slice03136 slice03144) (@BD01.combine tile 8 8 3152 slice03152 slice03160)) (@BD01.combine tile 16 16 3168 (@BD01.combine tile 8 8 3168 slice03168 slice03176) (@BD01.combine tile 8 8 3184 slice03184 slice03192)))

end BinaryDeletion.BD05
