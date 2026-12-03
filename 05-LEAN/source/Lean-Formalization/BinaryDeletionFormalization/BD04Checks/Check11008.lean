module

public import BinaryDeletionFormalization.BD04Weights

public section
namespace BinaryDeletion.BD04

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice11008 : BD01.scan qualifies 32 11008 = true := by decide +kernel
private theorem slice11040 : BD01.scan qualifies 32 11040 = true := by decide +kernel
private theorem slice11072 : BD01.scan qualifies 32 11072 = true := by decide +kernel
private theorem slice11104 : BD01.scan qualifies 32 11104 = true := by decide +kernel
private theorem slice11136 : BD01.scan qualifies 32 11136 = true := by decide +kernel
private theorem slice11168 : BD01.scan qualifies 32 11168 = true := by decide +kernel
private theorem slice11200 : BD01.scan qualifies 32 11200 = true := by decide +kernel
private theorem slice11232 : BD01.scan qualifies 32 11232 = true := by decide +kernel

theorem check11008 : BD01.scan qualifies 256 11008 = true :=
  (@BD01.combine qualifies 128 128 11008 (@BD01.combine qualifies 64 64 11008 (@BD01.combine qualifies 32 32 11008 slice11008 slice11040) (@BD01.combine qualifies 32 32 11072 slice11072 slice11104)) (@BD01.combine qualifies 64 64 11136 (@BD01.combine qualifies 32 32 11136 slice11136 slice11168) (@BD01.combine qualifies 32 32 11200 slice11200 slice11232)))

end BinaryDeletion.BD04
