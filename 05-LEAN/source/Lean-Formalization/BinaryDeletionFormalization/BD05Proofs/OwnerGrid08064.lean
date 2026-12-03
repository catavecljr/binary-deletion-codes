module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice08064 : BD01.scan tile 8 8064 = true := by decide +kernel
private theorem slice08072 : BD01.scan tile 8 8072 = true := by decide +kernel
private theorem slice08080 : BD01.scan tile 8 8080 = true := by decide +kernel
private theorem slice08088 : BD01.scan tile 8 8088 = true := by decide +kernel
private theorem slice08096 : BD01.scan tile 8 8096 = true := by decide +kernel
private theorem slice08104 : BD01.scan tile 8 8104 = true := by decide +kernel
private theorem slice08112 : BD01.scan tile 8 8112 = true := by decide +kernel
private theorem slice08120 : BD01.scan tile 8 8120 = true := by decide +kernel

theorem checkOwnerGrid08064 : BD01.scan tile 64 8064 = true :=
  (@BD01.combine tile 32 32 8064 (@BD01.combine tile 16 16 8064 (@BD01.combine tile 8 8 8064 slice08064 slice08072) (@BD01.combine tile 8 8 8080 slice08080 slice08088)) (@BD01.combine tile 16 16 8096 (@BD01.combine tile 8 8 8096 slice08096 slice08104) (@BD01.combine tile 8 8 8112 slice08112 slice08120)))

end BinaryDeletion.BD05
