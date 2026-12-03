module

public import BinaryDeletionFormalization.BD04Weights

public section
namespace BinaryDeletion.BD04

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice06656 : BD01.scan qualifies 32 6656 = true := by decide +kernel
private theorem slice06688 : BD01.scan qualifies 32 6688 = true := by decide +kernel
private theorem slice06720 : BD01.scan qualifies 32 6720 = true := by decide +kernel
private theorem slice06752 : BD01.scan qualifies 32 6752 = true := by decide +kernel
private theorem slice06784 : BD01.scan qualifies 32 6784 = true := by decide +kernel
private theorem slice06816 : BD01.scan qualifies 32 6816 = true := by decide +kernel
private theorem slice06848 : BD01.scan qualifies 32 6848 = true := by decide +kernel
private theorem slice06880 : BD01.scan qualifies 32 6880 = true := by decide +kernel

theorem check06656 : BD01.scan qualifies 256 6656 = true :=
  (@BD01.combine qualifies 128 128 6656 (@BD01.combine qualifies 64 64 6656 (@BD01.combine qualifies 32 32 6656 slice06656 slice06688) (@BD01.combine qualifies 32 32 6720 slice06720 slice06752)) (@BD01.combine qualifies 64 64 6784 (@BD01.combine qualifies 32 32 6784 slice06784 slice06816) (@BD01.combine qualifies 32 32 6848 slice06848 slice06880)))

end BinaryDeletion.BD04
