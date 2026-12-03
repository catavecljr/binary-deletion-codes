module

public import BinaryDeletionFormalization.BD04Weights

public section
namespace BinaryDeletion.BD04

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice11520 : BD01.scan qualifies 32 11520 = true := by decide +kernel
private theorem slice11552 : BD01.scan qualifies 32 11552 = true := by decide +kernel
private theorem slice11584 : BD01.scan qualifies 32 11584 = true := by decide +kernel
private theorem slice11616 : BD01.scan qualifies 32 11616 = true := by decide +kernel
private theorem slice11648 : BD01.scan qualifies 32 11648 = true := by decide +kernel
private theorem slice11680 : BD01.scan qualifies 32 11680 = true := by decide +kernel
private theorem slice11712 : BD01.scan qualifies 32 11712 = true := by decide +kernel
private theorem slice11744 : BD01.scan qualifies 32 11744 = true := by decide +kernel

theorem check11520 : BD01.scan qualifies 256 11520 = true :=
  (@BD01.combine qualifies 128 128 11520 (@BD01.combine qualifies 64 64 11520 (@BD01.combine qualifies 32 32 11520 slice11520 slice11552) (@BD01.combine qualifies 32 32 11584 slice11584 slice11616)) (@BD01.combine qualifies 64 64 11648 (@BD01.combine qualifies 32 32 11648 slice11648 slice11680) (@BD01.combine qualifies 32 32 11712 slice11712 slice11744)))

end BinaryDeletion.BD04
