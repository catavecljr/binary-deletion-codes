module

public import BinaryDeletionFormalization.BD04Weights

public section
namespace BinaryDeletion.BD04

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice15616 : BD01.scan qualifies 32 15616 = true := by decide +kernel
private theorem slice15648 : BD01.scan qualifies 32 15648 = true := by decide +kernel
private theorem slice15680 : BD01.scan qualifies 32 15680 = true := by decide +kernel
private theorem slice15712 : BD01.scan qualifies 32 15712 = true := by decide +kernel
private theorem slice15744 : BD01.scan qualifies 32 15744 = true := by decide +kernel
private theorem slice15776 : BD01.scan qualifies 32 15776 = true := by decide +kernel
private theorem slice15808 : BD01.scan qualifies 32 15808 = true := by decide +kernel
private theorem slice15840 : BD01.scan qualifies 32 15840 = true := by decide +kernel

theorem check15616 : BD01.scan qualifies 256 15616 = true :=
  (@BD01.combine qualifies 128 128 15616 (@BD01.combine qualifies 64 64 15616 (@BD01.combine qualifies 32 32 15616 slice15616 slice15648) (@BD01.combine qualifies 32 32 15680 slice15680 slice15712)) (@BD01.combine qualifies 64 64 15744 (@BD01.combine qualifies 32 32 15744 slice15744 slice15776) (@BD01.combine qualifies 32 32 15808 slice15808 slice15840)))

end BinaryDeletion.BD04
