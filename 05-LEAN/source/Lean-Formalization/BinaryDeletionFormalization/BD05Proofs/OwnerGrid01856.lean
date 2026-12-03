module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice01856 : BD01.scan tile 8 1856 = true := by decide +kernel
private theorem slice01864 : BD01.scan tile 8 1864 = true := by decide +kernel
private theorem slice01872 : BD01.scan tile 8 1872 = true := by decide +kernel
private theorem slice01880 : BD01.scan tile 8 1880 = true := by decide +kernel
private theorem slice01888 : BD01.scan tile 8 1888 = true := by decide +kernel
private theorem slice01896 : BD01.scan tile 8 1896 = true := by decide +kernel
private theorem slice01904 : BD01.scan tile 8 1904 = true := by decide +kernel
private theorem slice01912 : BD01.scan tile 8 1912 = true := by decide +kernel

theorem checkOwnerGrid01856 : BD01.scan tile 64 1856 = true :=
  (@BD01.combine tile 32 32 1856 (@BD01.combine tile 16 16 1856 (@BD01.combine tile 8 8 1856 slice01856 slice01864) (@BD01.combine tile 8 8 1872 slice01872 slice01880)) (@BD01.combine tile 16 16 1888 (@BD01.combine tile 8 8 1888 slice01888 slice01896) (@BD01.combine tile 8 8 1904 slice01904 slice01912)))

end BinaryDeletion.BD05
