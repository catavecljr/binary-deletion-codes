module

public import BinaryDeletionFormalization.BD04Weights

public section
namespace BinaryDeletion.BD04

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice11776 : BD01.scan qualifies 32 11776 = true := by decide +kernel
private theorem slice11808 : BD01.scan qualifies 32 11808 = true := by decide +kernel
private theorem slice11840 : BD01.scan qualifies 32 11840 = true := by decide +kernel
private theorem slice11872 : BD01.scan qualifies 32 11872 = true := by decide +kernel
private theorem slice11904 : BD01.scan qualifies 32 11904 = true := by decide +kernel
private theorem slice11936 : BD01.scan qualifies 32 11936 = true := by decide +kernel
private theorem slice11968 : BD01.scan qualifies 32 11968 = true := by decide +kernel
private theorem slice12000 : BD01.scan qualifies 32 12000 = true := by decide +kernel

theorem check11776 : BD01.scan qualifies 256 11776 = true :=
  (@BD01.combine qualifies 128 128 11776 (@BD01.combine qualifies 64 64 11776 (@BD01.combine qualifies 32 32 11776 slice11776 slice11808) (@BD01.combine qualifies 32 32 11840 slice11840 slice11872)) (@BD01.combine qualifies 64 64 11904 (@BD01.combine qualifies 32 32 11904 slice11904 slice11936) (@BD01.combine qualifies 32 32 11968 slice11968 slice12000)))

end BinaryDeletion.BD04
