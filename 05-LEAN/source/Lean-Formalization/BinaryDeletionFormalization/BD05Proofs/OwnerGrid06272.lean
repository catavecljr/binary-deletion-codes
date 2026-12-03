module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice06272 : BD01.scan tile 8 6272 = true := by decide +kernel
private theorem slice06280 : BD01.scan tile 8 6280 = true := by decide +kernel
private theorem slice06288 : BD01.scan tile 8 6288 = true := by decide +kernel
private theorem slice06296 : BD01.scan tile 8 6296 = true := by decide +kernel
private theorem slice06304 : BD01.scan tile 8 6304 = true := by decide +kernel
private theorem slice06312 : BD01.scan tile 8 6312 = true := by decide +kernel
private theorem slice06320 : BD01.scan tile 8 6320 = true := by decide +kernel
private theorem slice06328 : BD01.scan tile 8 6328 = true := by decide +kernel

theorem checkOwnerGrid06272 : BD01.scan tile 64 6272 = true :=
  (@BD01.combine tile 32 32 6272 (@BD01.combine tile 16 16 6272 (@BD01.combine tile 8 8 6272 slice06272 slice06280) (@BD01.combine tile 8 8 6288 slice06288 slice06296)) (@BD01.combine tile 16 16 6304 (@BD01.combine tile 8 8 6304 slice06304 slice06312) (@BD01.combine tile 8 8 6320 slice06320 slice06328)))

end BinaryDeletion.BD05
