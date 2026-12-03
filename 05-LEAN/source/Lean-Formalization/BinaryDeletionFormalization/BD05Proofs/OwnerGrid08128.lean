module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice08128 : BD01.scan tile 8 8128 = true := by decide +kernel
private theorem slice08136 : BD01.scan tile 8 8136 = true := by decide +kernel
private theorem slice08144 : BD01.scan tile 8 8144 = true := by decide +kernel
private theorem slice08152 : BD01.scan tile 8 8152 = true := by decide +kernel
private theorem slice08160 : BD01.scan tile 8 8160 = true := by decide +kernel
private theorem slice08168 : BD01.scan tile 8 8168 = true := by decide +kernel
private theorem slice08176 : BD01.scan tile 8 8176 = true := by decide +kernel
private theorem slice08184 : BD01.scan tile 8 8184 = true := by decide +kernel

theorem checkOwnerGrid08128 : BD01.scan tile 64 8128 = true :=
  (@BD01.combine tile 32 32 8128 (@BD01.combine tile 16 16 8128 (@BD01.combine tile 8 8 8128 slice08128 slice08136) (@BD01.combine tile 8 8 8144 slice08144 slice08152)) (@BD01.combine tile 16 16 8160 (@BD01.combine tile 8 8 8160 slice08160 slice08168) (@BD01.combine tile 8 8 8176 slice08176 slice08184)))

end BinaryDeletion.BD05
