module

public import BinaryDeletionFormalization.BD04Weights

public section
namespace BinaryDeletion.BD04

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice06144 : BD01.scan qualifies 32 6144 = true := by decide +kernel
private theorem slice06176 : BD01.scan qualifies 32 6176 = true := by decide +kernel
private theorem slice06208 : BD01.scan qualifies 32 6208 = true := by decide +kernel
private theorem slice06240 : BD01.scan qualifies 32 6240 = true := by decide +kernel
private theorem slice06272 : BD01.scan qualifies 32 6272 = true := by decide +kernel
private theorem slice06304 : BD01.scan qualifies 32 6304 = true := by decide +kernel
private theorem slice06336 : BD01.scan qualifies 32 6336 = true := by decide +kernel
private theorem slice06368 : BD01.scan qualifies 32 6368 = true := by decide +kernel

theorem check06144 : BD01.scan qualifies 256 6144 = true :=
  (@BD01.combine qualifies 128 128 6144 (@BD01.combine qualifies 64 64 6144 (@BD01.combine qualifies 32 32 6144 slice06144 slice06176) (@BD01.combine qualifies 32 32 6208 slice06208 slice06240)) (@BD01.combine qualifies 64 64 6272 (@BD01.combine qualifies 32 32 6272 slice06272 slice06304) (@BD01.combine qualifies 32 32 6336 slice06336 slice06368)))

end BinaryDeletion.BD04
