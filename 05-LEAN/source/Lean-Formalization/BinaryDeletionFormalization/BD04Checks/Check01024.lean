module

public import BinaryDeletionFormalization.BD04Weights

public section
namespace BinaryDeletion.BD04

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice01024 : BD01.scan qualifies 32 1024 = true := by decide +kernel
private theorem slice01056 : BD01.scan qualifies 32 1056 = true := by decide +kernel
private theorem slice01088 : BD01.scan qualifies 32 1088 = true := by decide +kernel
private theorem slice01120 : BD01.scan qualifies 32 1120 = true := by decide +kernel
private theorem slice01152 : BD01.scan qualifies 32 1152 = true := by decide +kernel
private theorem slice01184 : BD01.scan qualifies 32 1184 = true := by decide +kernel
private theorem slice01216 : BD01.scan qualifies 32 1216 = true := by decide +kernel
private theorem slice01248 : BD01.scan qualifies 32 1248 = true := by decide +kernel

theorem check01024 : BD01.scan qualifies 256 1024 = true :=
  (@BD01.combine qualifies 128 128 1024 (@BD01.combine qualifies 64 64 1024 (@BD01.combine qualifies 32 32 1024 slice01024 slice01056) (@BD01.combine qualifies 32 32 1088 slice01088 slice01120)) (@BD01.combine qualifies 64 64 1152 (@BD01.combine qualifies 32 32 1152 slice01152 slice01184) (@BD01.combine qualifies 32 32 1216 slice01216 slice01248)))

end BinaryDeletion.BD04
