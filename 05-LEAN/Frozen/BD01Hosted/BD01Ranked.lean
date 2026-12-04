import BD01Ranked00000
import BD01Ranked00128
import BD01Ranked00256
import BD01Ranked00384
import BD01Ranked00512
import BD01Ranked00640
import BD01Ranked00768
import BD01Ranked00896
import BD01Ranked01024
import BD01Ranked01152
import BD01Ranked01280
import BD01Ranked01408
import BD01Ranked01536
import BD01Ranked01664
import BD01Ranked01792
import BD01Ranked01920
import BD01Ranked02048
import BD01Ranked02176
import BD01Ranked02304
import BD01Ranked02432
import BD01Ranked02560
import BD01Ranked02688
import BD01Ranked02816
import BD01Ranked02944
import BD01Ranked03072
import BD01Ranked03200
import BD01Ranked03328
import BD01Ranked03456

namespace BinaryDeletion.Frozen.BD01.Raw
def row (i : Nat) : Nat :=
  if i < 3498 then (if i / 128 < 14 then (if i / 128 < 7 then (if i / 128 < 3 then (if i / 128 < 1 then row00000 i else (if i / 128 < 2 then row00128 i else row00256 i)) else (if i / 128 < 5 then (if i / 128 < 4 then row00384 i else row00512 i) else (if i / 128 < 6 then row00640 i else row00768 i))) else (if i / 128 < 10 then (if i / 128 < 8 then row00896 i else (if i / 128 < 9 then row01024 i else row01152 i)) else (if i / 128 < 12 then (if i / 128 < 11 then row01280 i else row01408 i) else (if i / 128 < 13 then row01536 i else row01664 i)))) else (if i / 128 < 21 then (if i / 128 < 17 then (if i / 128 < 15 then row01792 i else (if i / 128 < 16 then row01920 i else row02048 i)) else (if i / 128 < 19 then (if i / 128 < 18 then row02176 i else row02304 i) else (if i / 128 < 20 then row02432 i else row02560 i))) else (if i / 128 < 24 then (if i / 128 < 22 then row02688 i else (if i / 128 < 23 then row02816 i else row02944 i)) else (if i / 128 < 26 then (if i / 128 < 25 then row03072 i else row03200 i) else (if i / 128 < 27 then row03328 i else row03456 i))))) else 0
def tree : ByteArray := ⟨Array.replicate 1990243 1⟩
def tagAt (i : Nat) : Option UInt8 := if i < 1990243 then some 1 else none

theorem treeSize : tree.size = 1990243 := by simp [tree, ByteArray.size]
theorem tagAt_eq (i : Nat) : tree.data[i]? = tagAt i := by
  simp [tree, tagAt, Array.getElem?_replicate]

end BinaryDeletion.Frozen.BD01.Raw
