
import BinaryDeletionFormalization

open BinaryDeletion BinaryDeletion.BD01 BinaryDeletion.CliqueSearch

private def report (name : String) (result : Bool) : IO Unit := do
  IO.println (name ++ ": " ++ toString result)
  unless result do
    throw (IO.userError (name ++ " failed"))

/-- Executes the certificate diagnostics. No theorem is produced by this command. -/
def main : IO Unit := do
  report "word/ball table" (scan (wordsOK model) model.size 0)
  report "word routing" (scan (routeOK model) 4096 0)
  report "output owners" (scan (ownersOK model) 512 0)
  report "edge table" (scan (edgesOK model) model.size 0)
  report "root colouring" (rootTodo == uncovered model.row model.size 10 (allVertices model))
  report "all root search branches" (scan topCheck model.size 0)
