module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece18944 : BD01.scan routes 32 18944 = true := by decide +kernel
private theorem piece18976 : BD01.scan routes 32 18976 = true := by decide +kernel
private theorem piece19008 : BD01.scan routes 32 19008 = true := by decide +kernel
private theorem piece19040 : BD01.scan routes 32 19040 = true := by decide +kernel
private theorem piece19072 : BD01.scan routes 32 19072 = true := by decide +kernel
private theorem piece19104 : BD01.scan routes 32 19104 = true := by decide +kernel
private theorem piece19136 : BD01.scan routes 32 19136 = true := by decide +kernel
private theorem piece19168 : BD01.scan routes 32 19168 = true := by decide +kernel

theorem checkRoutes18944 : BD01.scan routes 256 18944 = true :=
  (@BD01.combine routes 128 128 18944 (@BD01.combine routes 64 64 18944 (@BD01.combine routes 32 32 18944 piece18944 piece18976) (@BD01.combine routes 32 32 19008 piece19008 piece19040)) (@BD01.combine routes 64 64 19072 (@BD01.combine routes 32 32 19072 piece19072 piece19104) (@BD01.combine routes 32 32 19136 piece19136 piece19168)))

end BinaryDeletion.BD05
