module

public import BinaryDeletionFormalization.BD04Weights

public section
namespace BinaryDeletion.BD04

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice01792 : BD01.scan qualifies 32 1792 = true := by decide +kernel
private theorem slice01824 : BD01.scan qualifies 32 1824 = true := by decide +kernel
private theorem slice01856 : BD01.scan qualifies 32 1856 = true := by decide +kernel
private theorem slice01888 : BD01.scan qualifies 32 1888 = true := by decide +kernel
private theorem slice01920 : BD01.scan qualifies 32 1920 = true := by decide +kernel
private theorem slice01952 : BD01.scan qualifies 32 1952 = true := by decide +kernel
private theorem slice01984 : BD01.scan qualifies 32 1984 = true := by decide +kernel
private theorem slice02016 : BD01.scan qualifies 32 2016 = true := by decide +kernel

theorem check01792 : BD01.scan qualifies 256 1792 = true :=
  (@BD01.combine qualifies 128 128 1792 (@BD01.combine qualifies 64 64 1792 (@BD01.combine qualifies 32 32 1792 slice01792 slice01824) (@BD01.combine qualifies 32 32 1856 slice01856 slice01888)) (@BD01.combine qualifies 64 64 1920 (@BD01.combine qualifies 32 32 1920 slice01920 slice01952) (@BD01.combine qualifies 32 32 1984 slice01984 slice02016)))

end BinaryDeletion.BD04
