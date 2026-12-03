module

public import BinaryDeletionFormalization.BD04Weights

public section
namespace BinaryDeletion.BD04

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice08960 : BD01.scan qualifies 32 8960 = true := by decide +kernel
private theorem slice08992 : BD01.scan qualifies 32 8992 = true := by decide +kernel
private theorem slice09024 : BD01.scan qualifies 32 9024 = true := by decide +kernel
private theorem slice09056 : BD01.scan qualifies 32 9056 = true := by decide +kernel
private theorem slice09088 : BD01.scan qualifies 32 9088 = true := by decide +kernel
private theorem slice09120 : BD01.scan qualifies 32 9120 = true := by decide +kernel
private theorem slice09152 : BD01.scan qualifies 32 9152 = true := by decide +kernel
private theorem slice09184 : BD01.scan qualifies 32 9184 = true := by decide +kernel

theorem check08960 : BD01.scan qualifies 256 8960 = true :=
  (@BD01.combine qualifies 128 128 8960 (@BD01.combine qualifies 64 64 8960 (@BD01.combine qualifies 32 32 8960 slice08960 slice08992) (@BD01.combine qualifies 32 32 9024 slice09024 slice09056)) (@BD01.combine qualifies 64 64 9088 (@BD01.combine qualifies 32 32 9088 slice09088 slice09120) (@BD01.combine qualifies 32 32 9152 slice09152 slice09184)))

end BinaryDeletion.BD04
