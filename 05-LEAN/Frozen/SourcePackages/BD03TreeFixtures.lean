import BD03Ranked
import PackageTreeFixtures

open BinaryDeletion.Frozen.BD03.Raw

def main (args : List String) : IO Unit := do
  let [path] := args | throw (IO.userError "expected the frozen tree filename")
  FrozenPackageFixtures.check row 6006 9548 tree path
