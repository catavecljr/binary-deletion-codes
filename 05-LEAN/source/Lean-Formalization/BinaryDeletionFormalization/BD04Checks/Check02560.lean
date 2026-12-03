module

public import BinaryDeletionFormalization.BD04Weights

public section
namespace BinaryDeletion.BD04

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice02560 : BD01.scan qualifies 32 2560 = true := by decide +kernel
private theorem slice02592 : BD01.scan qualifies 32 2592 = true := by decide +kernel
private theorem slice02624 : BD01.scan qualifies 32 2624 = true := by decide +kernel
private theorem slice02656 : BD01.scan qualifies 32 2656 = true := by decide +kernel
private theorem slice02688 : BD01.scan qualifies 32 2688 = true := by decide +kernel
private theorem slice02720 : BD01.scan qualifies 32 2720 = true := by decide +kernel
private theorem slice02752 : BD01.scan qualifies 32 2752 = true := by decide +kernel
private theorem slice02784 : BD01.scan qualifies 32 2784 = true := by decide +kernel

theorem check02560 : BD01.scan qualifies 256 2560 = true :=
  (@BD01.combine qualifies 128 128 2560 (@BD01.combine qualifies 64 64 2560 (@BD01.combine qualifies 32 32 2560 slice02560 slice02592) (@BD01.combine qualifies 32 32 2624 slice02624 slice02656)) (@BD01.combine qualifies 64 64 2688 (@BD01.combine qualifies 32 32 2688 slice02688 slice02720) (@BD01.combine qualifies 32 32 2752 slice02752 slice02784)))

end BinaryDeletion.BD04
