module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice03328 : BD01.scan tile 8 3328 = true := by decide +kernel
private theorem slice03336 : BD01.scan tile 8 3336 = true := by decide +kernel
private theorem slice03344 : BD01.scan tile 8 3344 = true := by decide +kernel
private theorem slice03352 : BD01.scan tile 8 3352 = true := by decide +kernel
private theorem slice03360 : BD01.scan tile 8 3360 = true := by decide +kernel
private theorem slice03368 : BD01.scan tile 8 3368 = true := by decide +kernel
private theorem slice03376 : BD01.scan tile 8 3376 = true := by decide +kernel
private theorem slice03384 : BD01.scan tile 8 3384 = true := by decide +kernel

theorem checkOwnerGrid03328 : BD01.scan tile 64 3328 = true :=
  (@BD01.combine tile 32 32 3328 (@BD01.combine tile 16 16 3328 (@BD01.combine tile 8 8 3328 slice03328 slice03336) (@BD01.combine tile 8 8 3344 slice03344 slice03352)) (@BD01.combine tile 16 16 3360 (@BD01.combine tile 8 8 3360 slice03360 slice03368) (@BD01.combine tile 8 8 3376 slice03376 slice03384)))

end BinaryDeletion.BD05
