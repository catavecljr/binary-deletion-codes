module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece11776 : BD01.scan routes 32 11776 = true := by decide +kernel
private theorem piece11808 : BD01.scan routes 32 11808 = true := by decide +kernel
private theorem piece11840 : BD01.scan routes 32 11840 = true := by decide +kernel
private theorem piece11872 : BD01.scan routes 32 11872 = true := by decide +kernel
private theorem piece11904 : BD01.scan routes 32 11904 = true := by decide +kernel
private theorem piece11936 : BD01.scan routes 32 11936 = true := by decide +kernel
private theorem piece11968 : BD01.scan routes 32 11968 = true := by decide +kernel
private theorem piece12000 : BD01.scan routes 32 12000 = true := by decide +kernel

theorem checkRoutes11776 : BD01.scan routes 256 11776 = true :=
  (@BD01.combine routes 128 128 11776 (@BD01.combine routes 64 64 11776 (@BD01.combine routes 32 32 11776 piece11776 piece11808) (@BD01.combine routes 32 32 11840 piece11840 piece11872)) (@BD01.combine routes 64 64 11904 (@BD01.combine routes 32 32 11904 piece11904 piece11936) (@BD01.combine routes 32 32 11968 piece11968 piece12000)))

end BinaryDeletion.BD05
