module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice04800 : BD01.scan tile 8 4800 = true := by decide +kernel
private theorem slice04808 : BD01.scan tile 8 4808 = true := by decide +kernel
private theorem slice04816 : BD01.scan tile 8 4816 = true := by decide +kernel
private theorem slice04824 : BD01.scan tile 8 4824 = true := by decide +kernel
private theorem slice04832 : BD01.scan tile 8 4832 = true := by decide +kernel
private theorem slice04840 : BD01.scan tile 8 4840 = true := by decide +kernel
private theorem slice04848 : BD01.scan tile 8 4848 = true := by decide +kernel
private theorem slice04856 : BD01.scan tile 8 4856 = true := by decide +kernel

theorem checkOwnerGrid04800 : BD01.scan tile 64 4800 = true :=
  (@BD01.combine tile 32 32 4800 (@BD01.combine tile 16 16 4800 (@BD01.combine tile 8 8 4800 slice04800 slice04808) (@BD01.combine tile 8 8 4816 slice04816 slice04824)) (@BD01.combine tile 16 16 4832 (@BD01.combine tile 8 8 4832 slice04832 slice04840) (@BD01.combine tile 8 8 4848 slice04848 slice04856)))

end BinaryDeletion.BD05
