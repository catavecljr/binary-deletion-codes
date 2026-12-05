import BD05Ranked
import PackageTreeFixtures

open BinaryDeletion.Frozen.BD05.Raw

def main (args : List String) : IO Unit := do
  let [path] := args | throw (IO.userError "expected the frozen tree filename")
  FrozenPackageFixtures.check row 22880 2668 tree path
