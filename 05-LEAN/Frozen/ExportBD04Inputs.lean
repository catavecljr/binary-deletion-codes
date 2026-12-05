import FrozenBD04Inputs

open BinaryDeletion.Frozen.BD04

def main (args : List String) : IO Unit := do
  let [dir] := args | throw (IO.userError "expected output directory")
  let output : System.FilePath := dir
  IO.FS.writeBinFile (output / "balls_14_5.bin") ballBytes
  IO.FS.writeBinFile (output / "no_clique_tree_14_5.bin") treeBytes
