import BD01Ranked
import FrozenWide

open BinaryDeletion.Frozen.BD01

-- The release theorem uses this checker, this ranked row function and target 11.
private def check (label : String) (tree : Array UInt8) (expected : Option Nat) : IO Unit := do
  let result := BinaryDeletion.FrozenWide.replayFile Raw.row 15 3498 tree 11
  IO.println s!"{label}: bytes={tree.size} result={repr result}"
  unless result == expected do throw (IO.userError s!"unexpected result for {label}")

def main (args : List String) : IO Unit := do
  let [path, mode] := args | throw (IO.userError "expected the frozen tree path and test name")
  let tree ← IO.FS.readBinFile path
  unless tree == Raw.tree && tree.size == 1990243 do
    throw (IO.userError "tree differs from the Lean input")
  let bytes := tree.data
  match mode with
  | "original" => check mode bytes (some 1990243)
  | "truncated" => check mode bytes.pop none
  | "trailing" => check mode (bytes.push 1) none
  | "illegal-root-tag" => check mode (bytes.set! 0 2) none
  | "wrong-root-leaf" => check mode (bytes.set! 0 0) none
  | "wrong-child-leaf" => check mode (bytes.set! 1 0) none
  | "missing-required-child" => check mode (bytes.extract 0 1) none
  | "valid-zero-tag" =>
    let result := BinaryDeletion.FrozenWide.replayFile (fun _ => 0) 2 1 #[0] 2
    IO.println s!"{mode}: bytes=1 result={repr result}"
    unless result == some 1 do throw (IO.userError "valid cardinality leaf rejected")
  | _ => throw (IO.userError s!"unknown test {mode}")
