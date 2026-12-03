module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice05888 : BD01.scan tile 8 5888 = true := by decide +kernel
private theorem slice05896 : BD01.scan tile 8 5896 = true := by decide +kernel
private theorem slice05904 : BD01.scan tile 8 5904 = true := by decide +kernel
private theorem slice05912 : BD01.scan tile 8 5912 = true := by decide +kernel
private theorem slice05920 : BD01.scan tile 8 5920 = true := by decide +kernel
private theorem slice05928 : BD01.scan tile 8 5928 = true := by decide +kernel
private theorem slice05936 : BD01.scan tile 8 5936 = true := by decide +kernel
private theorem slice05944 : BD01.scan tile 8 5944 = true := by decide +kernel

theorem checkOwnerGrid05888 : BD01.scan tile 64 5888 = true :=
  (@BD01.combine tile 32 32 5888 (@BD01.combine tile 16 16 5888 (@BD01.combine tile 8 8 5888 slice05888 slice05896) (@BD01.combine tile 8 8 5904 slice05904 slice05912)) (@BD01.combine tile 16 16 5920 (@BD01.combine tile 8 8 5920 slice05920 slice05928) (@BD01.combine tile 8 8 5936 slice05936 slice05944)))

end BinaryDeletion.BD05
