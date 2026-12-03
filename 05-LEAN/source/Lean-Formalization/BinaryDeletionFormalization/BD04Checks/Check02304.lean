module

public import BinaryDeletionFormalization.BD04Weights

public section
namespace BinaryDeletion.BD04

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice02304 : BD01.scan qualifies 32 2304 = true := by decide +kernel
private theorem slice02336 : BD01.scan qualifies 32 2336 = true := by decide +kernel
private theorem slice02368 : BD01.scan qualifies 32 2368 = true := by decide +kernel
private theorem slice02400 : BD01.scan qualifies 32 2400 = true := by decide +kernel
private theorem slice02432 : BD01.scan qualifies 32 2432 = true := by decide +kernel
private theorem slice02464 : BD01.scan qualifies 32 2464 = true := by decide +kernel
private theorem slice02496 : BD01.scan qualifies 32 2496 = true := by decide +kernel
private theorem slice02528 : BD01.scan qualifies 32 2528 = true := by decide +kernel

theorem check02304 : BD01.scan qualifies 256 2304 = true :=
  (@BD01.combine qualifies 128 128 2304 (@BD01.combine qualifies 64 64 2304 (@BD01.combine qualifies 32 32 2304 slice02304 slice02336) (@BD01.combine qualifies 32 32 2368 slice02368 slice02400)) (@BD01.combine qualifies 64 64 2432 (@BD01.combine qualifies 32 32 2432 slice02432 slice02464) (@BD01.combine qualifies 32 32 2496 slice02496 slice02528)))

end BinaryDeletion.BD04
