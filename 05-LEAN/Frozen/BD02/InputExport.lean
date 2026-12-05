import FrozenBD02Inputs

open BinaryDeletion.Frozen.BD02

def main (args : List String) : IO Unit := do
  let [directory] := args | throw (IO.userError "expected an output directory")
  let out : System.FilePath := directory
  IO.FS.writeBinFile (out / "balls_12_4.bin") ballBytes
  IO.FS.writeBinFile (out / "no_clique_tree_12_4.bin") treeBytes
