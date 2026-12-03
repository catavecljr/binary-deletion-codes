module

public import BinaryDeletionFormalization.BD04Weights

public section
namespace BinaryDeletion.BD04

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice13056 : BD01.scan qualifies 32 13056 = true := by decide +kernel
private theorem slice13088 : BD01.scan qualifies 32 13088 = true := by decide +kernel
private theorem slice13120 : BD01.scan qualifies 32 13120 = true := by decide +kernel
private theorem slice13152 : BD01.scan qualifies 32 13152 = true := by decide +kernel
private theorem slice13184 : BD01.scan qualifies 32 13184 = true := by decide +kernel
private theorem slice13216 : BD01.scan qualifies 32 13216 = true := by decide +kernel
private theorem slice13248 : BD01.scan qualifies 32 13248 = true := by decide +kernel
private theorem slice13280 : BD01.scan qualifies 32 13280 = true := by decide +kernel

theorem check13056 : BD01.scan qualifies 256 13056 = true :=
  (@BD01.combine qualifies 128 128 13056 (@BD01.combine qualifies 64 64 13056 (@BD01.combine qualifies 32 32 13056 slice13056 slice13088) (@BD01.combine qualifies 32 32 13120 slice13120 slice13152)) (@BD01.combine qualifies 64 64 13184 (@BD01.combine qualifies 32 32 13184 slice13184 slice13216) (@BD01.combine qualifies 32 32 13248 slice13248 slice13280)))

end BinaryDeletion.BD04
