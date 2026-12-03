module

public import BinaryDeletionFormalization.BD04Weights

public section
namespace BinaryDeletion.BD04

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice07168 : BD01.scan qualifies 32 7168 = true := by decide +kernel
private theorem slice07200 : BD01.scan qualifies 32 7200 = true := by decide +kernel
private theorem slice07232 : BD01.scan qualifies 32 7232 = true := by decide +kernel
private theorem slice07264 : BD01.scan qualifies 32 7264 = true := by decide +kernel
private theorem slice07296 : BD01.scan qualifies 32 7296 = true := by decide +kernel
private theorem slice07328 : BD01.scan qualifies 32 7328 = true := by decide +kernel
private theorem slice07360 : BD01.scan qualifies 32 7360 = true := by decide +kernel
private theorem slice07392 : BD01.scan qualifies 32 7392 = true := by decide +kernel

theorem check07168 : BD01.scan qualifies 256 7168 = true :=
  (@BD01.combine qualifies 128 128 7168 (@BD01.combine qualifies 64 64 7168 (@BD01.combine qualifies 32 32 7168 slice07168 slice07200) (@BD01.combine qualifies 32 32 7232 slice07232 slice07264)) (@BD01.combine qualifies 64 64 7296 (@BD01.combine qualifies 32 32 7296 slice07296 slice07328) (@BD01.combine qualifies 32 32 7360 slice07360 slice07392)))

end BinaryDeletion.BD04
