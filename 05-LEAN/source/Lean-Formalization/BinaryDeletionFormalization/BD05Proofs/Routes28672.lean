module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece28672 : BD01.scan routes 32 28672 = true := by decide +kernel
private theorem piece28704 : BD01.scan routes 32 28704 = true := by decide +kernel
private theorem piece28736 : BD01.scan routes 32 28736 = true := by decide +kernel
private theorem piece28768 : BD01.scan routes 32 28768 = true := by decide +kernel
private theorem piece28800 : BD01.scan routes 32 28800 = true := by decide +kernel
private theorem piece28832 : BD01.scan routes 32 28832 = true := by decide +kernel
private theorem piece28864 : BD01.scan routes 32 28864 = true := by decide +kernel
private theorem piece28896 : BD01.scan routes 32 28896 = true := by decide +kernel

theorem checkRoutes28672 : BD01.scan routes 256 28672 = true :=
  (@BD01.combine routes 128 128 28672 (@BD01.combine routes 64 64 28672 (@BD01.combine routes 32 32 28672 piece28672 piece28704) (@BD01.combine routes 32 32 28736 piece28736 piece28768)) (@BD01.combine routes 64 64 28800 (@BD01.combine routes 32 32 28800 piece28800 piece28832) (@BD01.combine routes 32 32 28864 piece28864 piece28896)))

end BinaryDeletion.BD05
