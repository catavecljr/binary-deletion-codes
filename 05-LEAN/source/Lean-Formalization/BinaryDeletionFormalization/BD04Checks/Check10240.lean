module

public import BinaryDeletionFormalization.BD04Weights

public section
namespace BinaryDeletion.BD04

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice10240 : BD01.scan qualifies 32 10240 = true := by decide +kernel
private theorem slice10272 : BD01.scan qualifies 32 10272 = true := by decide +kernel
private theorem slice10304 : BD01.scan qualifies 32 10304 = true := by decide +kernel
private theorem slice10336 : BD01.scan qualifies 32 10336 = true := by decide +kernel
private theorem slice10368 : BD01.scan qualifies 32 10368 = true := by decide +kernel
private theorem slice10400 : BD01.scan qualifies 32 10400 = true := by decide +kernel
private theorem slice10432 : BD01.scan qualifies 32 10432 = true := by decide +kernel
private theorem slice10464 : BD01.scan qualifies 32 10464 = true := by decide +kernel

theorem check10240 : BD01.scan qualifies 256 10240 = true :=
  (@BD01.combine qualifies 128 128 10240 (@BD01.combine qualifies 64 64 10240 (@BD01.combine qualifies 32 32 10240 slice10240 slice10272) (@BD01.combine qualifies 32 32 10304 slice10304 slice10336)) (@BD01.combine qualifies 64 64 10368 (@BD01.combine qualifies 32 32 10368 slice10368 slice10400) (@BD01.combine qualifies 32 32 10432 slice10432 slice10464)))

end BinaryDeletion.BD04
