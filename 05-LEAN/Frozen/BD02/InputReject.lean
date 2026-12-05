import FrozenBD02Decode

open BinaryDeletion.Frozen
open BinaryDeletion.Frozen.BD02

def main : IO Unit := do
  let bytes := ballBytes.data
  let expected := candidateMasks 12 4
  unless (decodeBallRecords 32 ballBytes).any (· == expected) do
    throw (IO.userError "canonical BD-02 ball stream rejected")
  IO.println "canonical ball stream accepted"
  let cut := bytes.pop
  unless cut.size == 80255 && (decodeBallRecords 32 ⟨cut⟩).isNone do
    throw (IO.userError "truncated final record accepted")
  IO.println "truncated ball stream (80255 bytes): decoder returned none"
  let swapped := bytes.extract 32 64 ++ bytes.extract 0 32 ++ bytes.extract 64 bytes.size
  let repeated := bytes ++ bytes.extract (bytes.size - 32) bytes.size
  for (label, changed) in [("swapped first two rows", swapped), ("duplicate last row", repeated)] do
    if (decodeBallRecords 32 ⟨changed⟩).any (· == expected) then
      throw (IO.userError s!"accepted malformed candidate stream: {label}")
    IO.println s!"{label}: rejected"
