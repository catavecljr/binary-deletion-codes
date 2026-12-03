module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece22784 : BD01.scan routes 32 22784 = true := by decide +kernel
private theorem piece22816 : BD01.scan routes 32 22816 = true := by decide +kernel
private theorem piece22848 : BD01.scan routes 32 22848 = true := by decide +kernel
private theorem piece22880 : BD01.scan routes 32 22880 = true := by decide +kernel
private theorem piece22912 : BD01.scan routes 32 22912 = true := by decide +kernel
private theorem piece22944 : BD01.scan routes 32 22944 = true := by decide +kernel
private theorem piece22976 : BD01.scan routes 32 22976 = true := by decide +kernel
private theorem piece23008 : BD01.scan routes 32 23008 = true := by decide +kernel

theorem checkRoutes22784 : BD01.scan routes 256 22784 = true :=
  (@BD01.combine routes 128 128 22784 (@BD01.combine routes 64 64 22784 (@BD01.combine routes 32 32 22784 piece22784 piece22816) (@BD01.combine routes 32 32 22848 piece22848 piece22880)) (@BD01.combine routes 64 64 22912 (@BD01.combine routes 32 32 22912 piece22912 piece22944) (@BD01.combine routes 32 32 22976 piece22976 piece23008)))

end BinaryDeletion.BD05
