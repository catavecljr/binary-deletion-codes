module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice03072 : BD01.scan tile 8 3072 = true := by decide +kernel
private theorem slice03080 : BD01.scan tile 8 3080 = true := by decide +kernel
private theorem slice03088 : BD01.scan tile 8 3088 = true := by decide +kernel
private theorem slice03096 : BD01.scan tile 8 3096 = true := by decide +kernel
private theorem slice03104 : BD01.scan tile 8 3104 = true := by decide +kernel
private theorem slice03112 : BD01.scan tile 8 3112 = true := by decide +kernel
private theorem slice03120 : BD01.scan tile 8 3120 = true := by decide +kernel
private theorem slice03128 : BD01.scan tile 8 3128 = true := by decide +kernel

theorem checkOwnerGrid03072 : BD01.scan tile 64 3072 = true :=
  (@BD01.combine tile 32 32 3072 (@BD01.combine tile 16 16 3072 (@BD01.combine tile 8 8 3072 slice03072 slice03080) (@BD01.combine tile 8 8 3088 slice03088 slice03096)) (@BD01.combine tile 16 16 3104 (@BD01.combine tile 8 8 3104 slice03104 slice03112) (@BD01.combine tile 8 8 3120 slice03120 slice03128)))

end BinaryDeletion.BD05
