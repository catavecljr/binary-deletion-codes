module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice03968 : BD01.scan tile 8 3968 = true := by decide +kernel
private theorem slice03976 : BD01.scan tile 8 3976 = true := by decide +kernel
private theorem slice03984 : BD01.scan tile 8 3984 = true := by decide +kernel
private theorem slice03992 : BD01.scan tile 8 3992 = true := by decide +kernel
private theorem slice04000 : BD01.scan tile 8 4000 = true := by decide +kernel
private theorem slice04008 : BD01.scan tile 8 4008 = true := by decide +kernel
private theorem slice04016 : BD01.scan tile 8 4016 = true := by decide +kernel
private theorem slice04024 : BD01.scan tile 8 4024 = true := by decide +kernel

theorem checkOwnerGrid03968 : BD01.scan tile 64 3968 = true :=
  (@BD01.combine tile 32 32 3968 (@BD01.combine tile 16 16 3968 (@BD01.combine tile 8 8 3968 slice03968 slice03976) (@BD01.combine tile 8 8 3984 slice03984 slice03992)) (@BD01.combine tile 16 16 4000 (@BD01.combine tile 8 8 4000 slice04000 slice04008) (@BD01.combine tile 8 8 4016 slice04016 slice04024)))

end BinaryDeletion.BD05
