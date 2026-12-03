module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice07808 : BD01.scan tile 8 7808 = true := by decide +kernel
private theorem slice07816 : BD01.scan tile 8 7816 = true := by decide +kernel
private theorem slice07824 : BD01.scan tile 8 7824 = true := by decide +kernel
private theorem slice07832 : BD01.scan tile 8 7832 = true := by decide +kernel
private theorem slice07840 : BD01.scan tile 8 7840 = true := by decide +kernel
private theorem slice07848 : BD01.scan tile 8 7848 = true := by decide +kernel
private theorem slice07856 : BD01.scan tile 8 7856 = true := by decide +kernel
private theorem slice07864 : BD01.scan tile 8 7864 = true := by decide +kernel

theorem checkOwnerGrid07808 : BD01.scan tile 64 7808 = true :=
  (@BD01.combine tile 32 32 7808 (@BD01.combine tile 16 16 7808 (@BD01.combine tile 8 8 7808 slice07808 slice07816) (@BD01.combine tile 8 8 7824 slice07824 slice07832)) (@BD01.combine tile 16 16 7840 (@BD01.combine tile 8 8 7840 slice07840 slice07848) (@BD01.combine tile 8 8 7856 slice07856 slice07864)))

end BinaryDeletion.BD05
