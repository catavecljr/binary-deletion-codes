module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice05824 : BD01.scan tile 8 5824 = true := by decide +kernel
private theorem slice05832 : BD01.scan tile 8 5832 = true := by decide +kernel
private theorem slice05840 : BD01.scan tile 8 5840 = true := by decide +kernel
private theorem slice05848 : BD01.scan tile 8 5848 = true := by decide +kernel
private theorem slice05856 : BD01.scan tile 8 5856 = true := by decide +kernel
private theorem slice05864 : BD01.scan tile 8 5864 = true := by decide +kernel
private theorem slice05872 : BD01.scan tile 8 5872 = true := by decide +kernel
private theorem slice05880 : BD01.scan tile 8 5880 = true := by decide +kernel

theorem checkOwnerGrid05824 : BD01.scan tile 64 5824 = true :=
  (@BD01.combine tile 32 32 5824 (@BD01.combine tile 16 16 5824 (@BD01.combine tile 8 8 5824 slice05824 slice05832) (@BD01.combine tile 8 8 5840 slice05840 slice05848)) (@BD01.combine tile 16 16 5856 (@BD01.combine tile 8 8 5856 slice05856 slice05864) (@BD01.combine tile 8 8 5872 slice05872 slice05880)))

end BinaryDeletion.BD05
