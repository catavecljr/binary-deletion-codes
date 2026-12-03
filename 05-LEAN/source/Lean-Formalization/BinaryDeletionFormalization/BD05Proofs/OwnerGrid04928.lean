module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice04928 : BD01.scan tile 8 4928 = true := by decide +kernel
private theorem slice04936 : BD01.scan tile 8 4936 = true := by decide +kernel
private theorem slice04944 : BD01.scan tile 8 4944 = true := by decide +kernel
private theorem slice04952 : BD01.scan tile 8 4952 = true := by decide +kernel
private theorem slice04960 : BD01.scan tile 8 4960 = true := by decide +kernel
private theorem slice04968 : BD01.scan tile 8 4968 = true := by decide +kernel
private theorem slice04976 : BD01.scan tile 8 4976 = true := by decide +kernel
private theorem slice04984 : BD01.scan tile 8 4984 = true := by decide +kernel

theorem checkOwnerGrid04928 : BD01.scan tile 64 4928 = true :=
  (@BD01.combine tile 32 32 4928 (@BD01.combine tile 16 16 4928 (@BD01.combine tile 8 8 4928 slice04928 slice04936) (@BD01.combine tile 8 8 4944 slice04944 slice04952)) (@BD01.combine tile 16 16 4960 (@BD01.combine tile 8 8 4960 slice04960 slice04968) (@BD01.combine tile 8 8 4976 slice04976 slice04984)))

end BinaryDeletion.BD05
