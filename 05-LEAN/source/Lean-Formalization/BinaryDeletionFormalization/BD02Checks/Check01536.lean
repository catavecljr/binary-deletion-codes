module

public import BinaryDeletionFormalization.BD02Weights

public section
namespace BinaryDeletion.BD02

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice01536 : BD01.scan qualifies 32 1536 = true := by decide +kernel
private theorem slice01568 : BD01.scan qualifies 32 1568 = true := by decide +kernel
private theorem slice01600 : BD01.scan qualifies 32 1600 = true := by decide +kernel
private theorem slice01632 : BD01.scan qualifies 32 1632 = true := by decide +kernel
private theorem slice01664 : BD01.scan qualifies 32 1664 = true := by decide +kernel
private theorem slice01696 : BD01.scan qualifies 32 1696 = true := by decide +kernel
private theorem slice01728 : BD01.scan qualifies 32 1728 = true := by decide +kernel
private theorem slice01760 : BD01.scan qualifies 32 1760 = true := by decide +kernel

theorem check01536 : BD01.scan qualifies 256 1536 = true :=
  (@BD01.combine qualifies 128 128 1536 (@BD01.combine qualifies 64 64 1536 (@BD01.combine qualifies 32 32 1536 slice01536 slice01568) (@BD01.combine qualifies 32 32 1600 slice01600 slice01632)) (@BD01.combine qualifies 64 64 1664 (@BD01.combine qualifies 32 32 1664 slice01664 slice01696) (@BD01.combine qualifies 32 32 1728 slice01728 slice01760)))

end BinaryDeletion.BD02
