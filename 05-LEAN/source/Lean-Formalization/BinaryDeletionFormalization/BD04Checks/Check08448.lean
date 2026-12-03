module

public import BinaryDeletionFormalization.BD04Weights

public section
namespace BinaryDeletion.BD04

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice08448 : BD01.scan qualifies 32 8448 = true := by decide +kernel
private theorem slice08480 : BD01.scan qualifies 32 8480 = true := by decide +kernel
private theorem slice08512 : BD01.scan qualifies 32 8512 = true := by decide +kernel
private theorem slice08544 : BD01.scan qualifies 32 8544 = true := by decide +kernel
private theorem slice08576 : BD01.scan qualifies 32 8576 = true := by decide +kernel
private theorem slice08608 : BD01.scan qualifies 32 8608 = true := by decide +kernel
private theorem slice08640 : BD01.scan qualifies 32 8640 = true := by decide +kernel
private theorem slice08672 : BD01.scan qualifies 32 8672 = true := by decide +kernel

theorem check08448 : BD01.scan qualifies 256 8448 = true :=
  (@BD01.combine qualifies 128 128 8448 (@BD01.combine qualifies 64 64 8448 (@BD01.combine qualifies 32 32 8448 slice08448 slice08480) (@BD01.combine qualifies 32 32 8512 slice08512 slice08544)) (@BD01.combine qualifies 64 64 8576 (@BD01.combine qualifies 32 32 8576 slice08576 slice08608) (@BD01.combine qualifies 32 32 8640 slice08640 slice08672)))

end BinaryDeletion.BD04
