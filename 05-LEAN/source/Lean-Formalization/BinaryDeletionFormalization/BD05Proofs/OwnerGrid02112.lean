module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice02112 : BD01.scan tile 8 2112 = true := by decide +kernel
private theorem slice02120 : BD01.scan tile 8 2120 = true := by decide +kernel
private theorem slice02128 : BD01.scan tile 8 2128 = true := by decide +kernel
private theorem slice02136 : BD01.scan tile 8 2136 = true := by decide +kernel
private theorem slice02144 : BD01.scan tile 8 2144 = true := by decide +kernel
private theorem slice02152 : BD01.scan tile 8 2152 = true := by decide +kernel
private theorem slice02160 : BD01.scan tile 8 2160 = true := by decide +kernel
private theorem slice02168 : BD01.scan tile 8 2168 = true := by decide +kernel

theorem checkOwnerGrid02112 : BD01.scan tile 64 2112 = true :=
  (@BD01.combine tile 32 32 2112 (@BD01.combine tile 16 16 2112 (@BD01.combine tile 8 8 2112 slice02112 slice02120) (@BD01.combine tile 8 8 2128 slice02128 slice02136)) (@BD01.combine tile 16 16 2144 (@BD01.combine tile 8 8 2144 slice02144 slice02152) (@BD01.combine tile 8 8 2160 slice02160 slice02168)))

end BinaryDeletion.BD05
