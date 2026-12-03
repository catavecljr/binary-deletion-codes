module

public import BinaryDeletionFormalization.BD04Weights

public section
namespace BinaryDeletion.BD04

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice09984 : BD01.scan qualifies 32 9984 = true := by decide +kernel
private theorem slice10016 : BD01.scan qualifies 32 10016 = true := by decide +kernel
private theorem slice10048 : BD01.scan qualifies 32 10048 = true := by decide +kernel
private theorem slice10080 : BD01.scan qualifies 32 10080 = true := by decide +kernel
private theorem slice10112 : BD01.scan qualifies 32 10112 = true := by decide +kernel
private theorem slice10144 : BD01.scan qualifies 32 10144 = true := by decide +kernel
private theorem slice10176 : BD01.scan qualifies 32 10176 = true := by decide +kernel
private theorem slice10208 : BD01.scan qualifies 32 10208 = true := by decide +kernel

theorem check09984 : BD01.scan qualifies 256 9984 = true :=
  (@BD01.combine qualifies 128 128 9984 (@BD01.combine qualifies 64 64 9984 (@BD01.combine qualifies 32 32 9984 slice09984 slice10016) (@BD01.combine qualifies 32 32 10048 slice10048 slice10080)) (@BD01.combine qualifies 64 64 10112 (@BD01.combine qualifies 32 32 10112 slice10112 slice10144) (@BD01.combine qualifies 32 32 10176 slice10176 slice10208)))

end BinaryDeletion.BD04
