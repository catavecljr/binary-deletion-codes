module

public import BinaryDeletionFormalization.BD04Weights

public section
namespace BinaryDeletion.BD04

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice06912 : BD01.scan qualifies 32 6912 = true := by decide +kernel
private theorem slice06944 : BD01.scan qualifies 32 6944 = true := by decide +kernel
private theorem slice06976 : BD01.scan qualifies 32 6976 = true := by decide +kernel
private theorem slice07008 : BD01.scan qualifies 32 7008 = true := by decide +kernel
private theorem slice07040 : BD01.scan qualifies 32 7040 = true := by decide +kernel
private theorem slice07072 : BD01.scan qualifies 32 7072 = true := by decide +kernel
private theorem slice07104 : BD01.scan qualifies 32 7104 = true := by decide +kernel
private theorem slice07136 : BD01.scan qualifies 32 7136 = true := by decide +kernel

theorem check06912 : BD01.scan qualifies 256 6912 = true :=
  (@BD01.combine qualifies 128 128 6912 (@BD01.combine qualifies 64 64 6912 (@BD01.combine qualifies 32 32 6912 slice06912 slice06944) (@BD01.combine qualifies 32 32 6976 slice06976 slice07008)) (@BD01.combine qualifies 64 64 7040 (@BD01.combine qualifies 32 32 7040 slice07040 slice07072) (@BD01.combine qualifies 32 32 7104 slice07104 slice07136)))

end BinaryDeletion.BD04
