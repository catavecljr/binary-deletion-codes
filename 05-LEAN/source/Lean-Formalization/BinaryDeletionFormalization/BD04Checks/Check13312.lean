module

public import BinaryDeletionFormalization.BD04Weights

public section
namespace BinaryDeletion.BD04

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice13312 : BD01.scan qualifies 32 13312 = true := by decide +kernel
private theorem slice13344 : BD01.scan qualifies 32 13344 = true := by decide +kernel
private theorem slice13376 : BD01.scan qualifies 32 13376 = true := by decide +kernel
private theorem slice13408 : BD01.scan qualifies 32 13408 = true := by decide +kernel
private theorem slice13440 : BD01.scan qualifies 32 13440 = true := by decide +kernel
private theorem slice13472 : BD01.scan qualifies 32 13472 = true := by decide +kernel
private theorem slice13504 : BD01.scan qualifies 32 13504 = true := by decide +kernel
private theorem slice13536 : BD01.scan qualifies 32 13536 = true := by decide +kernel

theorem check13312 : BD01.scan qualifies 256 13312 = true :=
  (@BD01.combine qualifies 128 128 13312 (@BD01.combine qualifies 64 64 13312 (@BD01.combine qualifies 32 32 13312 slice13312 slice13344) (@BD01.combine qualifies 32 32 13376 slice13376 slice13408)) (@BD01.combine qualifies 64 64 13440 (@BD01.combine qualifies 32 32 13440 slice13440 slice13472) (@BD01.combine qualifies 32 32 13504 slice13504 slice13536)))

end BinaryDeletion.BD04
