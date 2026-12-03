module

public import BinaryDeletionFormalization.BD04Weights

public section
namespace BinaryDeletion.BD04

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice06400 : BD01.scan qualifies 32 6400 = true := by decide +kernel
private theorem slice06432 : BD01.scan qualifies 32 6432 = true := by decide +kernel
private theorem slice06464 : BD01.scan qualifies 32 6464 = true := by decide +kernel
private theorem slice06496 : BD01.scan qualifies 32 6496 = true := by decide +kernel
private theorem slice06528 : BD01.scan qualifies 32 6528 = true := by decide +kernel
private theorem slice06560 : BD01.scan qualifies 32 6560 = true := by decide +kernel
private theorem slice06592 : BD01.scan qualifies 32 6592 = true := by decide +kernel
private theorem slice06624 : BD01.scan qualifies 32 6624 = true := by decide +kernel

theorem check06400 : BD01.scan qualifies 256 6400 = true :=
  (@BD01.combine qualifies 128 128 6400 (@BD01.combine qualifies 64 64 6400 (@BD01.combine qualifies 32 32 6400 slice06400 slice06432) (@BD01.combine qualifies 32 32 6464 slice06464 slice06496)) (@BD01.combine qualifies 64 64 6528 (@BD01.combine qualifies 32 32 6528 slice06528 slice06560) (@BD01.combine qualifies 32 32 6592 slice06592 slice06624)))

end BinaryDeletion.BD04
