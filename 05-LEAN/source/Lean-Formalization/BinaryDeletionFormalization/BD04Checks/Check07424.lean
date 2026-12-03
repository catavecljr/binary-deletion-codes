module

public import BinaryDeletionFormalization.BD04Weights

public section
namespace BinaryDeletion.BD04

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice07424 : BD01.scan qualifies 32 7424 = true := by decide +kernel
private theorem slice07456 : BD01.scan qualifies 32 7456 = true := by decide +kernel
private theorem slice07488 : BD01.scan qualifies 32 7488 = true := by decide +kernel
private theorem slice07520 : BD01.scan qualifies 32 7520 = true := by decide +kernel
private theorem slice07552 : BD01.scan qualifies 32 7552 = true := by decide +kernel
private theorem slice07584 : BD01.scan qualifies 32 7584 = true := by decide +kernel
private theorem slice07616 : BD01.scan qualifies 32 7616 = true := by decide +kernel
private theorem slice07648 : BD01.scan qualifies 32 7648 = true := by decide +kernel

theorem check07424 : BD01.scan qualifies 256 7424 = true :=
  (@BD01.combine qualifies 128 128 7424 (@BD01.combine qualifies 64 64 7424 (@BD01.combine qualifies 32 32 7424 slice07424 slice07456) (@BD01.combine qualifies 32 32 7488 slice07488 slice07520)) (@BD01.combine qualifies 64 64 7552 (@BD01.combine qualifies 32 32 7552 slice07552 slice07584) (@BD01.combine qualifies 32 32 7616 slice07616 slice07648)))

end BinaryDeletion.BD04
