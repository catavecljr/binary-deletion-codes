module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice07360 : BD01.scan tile 8 7360 = true := by decide +kernel
private theorem slice07368 : BD01.scan tile 8 7368 = true := by decide +kernel
private theorem slice07376 : BD01.scan tile 8 7376 = true := by decide +kernel
private theorem slice07384 : BD01.scan tile 8 7384 = true := by decide +kernel
private theorem slice07392 : BD01.scan tile 8 7392 = true := by decide +kernel
private theorem slice07400 : BD01.scan tile 8 7400 = true := by decide +kernel
private theorem slice07408 : BD01.scan tile 8 7408 = true := by decide +kernel
private theorem slice07416 : BD01.scan tile 8 7416 = true := by decide +kernel

theorem checkOwnerGrid07360 : BD01.scan tile 64 7360 = true :=
  (@BD01.combine tile 32 32 7360 (@BD01.combine tile 16 16 7360 (@BD01.combine tile 8 8 7360 slice07360 slice07368) (@BD01.combine tile 8 8 7376 slice07376 slice07384)) (@BD01.combine tile 16 16 7392 (@BD01.combine tile 8 8 7392 slice07392 slice07400) (@BD01.combine tile 8 8 7408 slice07408 slice07416)))

end BinaryDeletion.BD05
