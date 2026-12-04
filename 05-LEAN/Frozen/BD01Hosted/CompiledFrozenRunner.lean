import Init

namespace FrozenWide

def diff (p q : Nat) : Nat := p ^^^ (p &&& q)
def single (v : Nat) : Nat := 1 <<< v

def pick (_ : Nat) (p : Nat) : Nat := ((p ^^^ (p &&& (p - 1)))).log2

def small (d : Nat) : Nat → Nat → Bool
  | 0, _ => false
  | k+1, p => if p = 0 then true else small d k (diff p (single (pick d p)))

def layer (row : Nat → Nat) (d : Nat) : Nat → Nat → Nat × List Nat
  | 0, _ => (0, [])
  | fuel + 1, p =>
    if p = 0 then (0, [])
    else
      let v := pick d p
      let rest := layer row d fuel (diff p (single v ||| row v))
      (single v ||| rest.1, v :: rest.2)

def uncovered (row : Nat → Nat) (d size : Nat) : Nat → Nat → Nat
  | 0, p => p
  | k+1, p => if p = 0 then 0 else uncovered row d size k (diff p (layer row d size p).1)

def schedule (row : Nat → Nat) (d size : Nat) :
    Nat → Nat → List Nat → Option (List Nat)
  | 0, p, acc => if p = 0 then some acc else none
  | fuel + 1, p, acc =>
    if p = 0 then some acc else
      let c := layer row d size p
      schedule row d size fuel (diff p c.1) (c.2.reverse ++ acc)

def visits (row : Nat → Nat) (child : Nat → Nat → Option Nat) (todo : Nat) :
    List Nat → Nat → Nat → Option Nat
  | [], p, pos => if p &&& todo = 0 then some pos else none
  | v :: vs, p, pos => do
    let next ← child (p &&& row v) pos
    visits row child todo vs (diff p (single v)) next

def node (row : Nat → Nat) (d size : Nat) (tagAt : Nat → Option UInt8) :
    Nat → Nat → Nat → Option Nat
  | 0, _, _ => none
  | k+1, p, pos => do
    let tag ← tagAt pos
    if small d (k+1) p then
      if tag == 0 then some (pos+1) else none
    else if tag == 1 && k != 0 then
      let todo := uncovered row d size k p
      let vs ← schedule row d size size todo []
      visits row (node row d size tagAt k) todo vs p (pos+1)
    else none

def replay (row : Nat → Nat) (d size len : Nat) (tagAt : Nat → Option UInt8) (k : Nat) :
    Option Nat := do
  let pos ← node row d size tagAt k (2 ^ size - 1) 0
  if pos == len then some pos else none

def replayFile (row : Nat → Nat) (d size : Nat) (bytes : Array UInt8) (k : Nat) :
    Option Nat :=
  replay row d size bytes.size (fun i => bytes[i]?) k


end FrozenWide



open FrozenWide

private def row (rows : Array Nat) (i : Nat) := rows[i]?.getD 0

private def readRows (raw : ByteArray) (stride n : Nat) : Array Nat := Id.run do
  let mut result := #[]
  for i in [:n] do
    let mut bits := 0
    for j in [:stride] do
      bits := bits <<< 8 ||| (raw.get! (i*stride+stride-1-j)).toNat
    result := result.push bits
  return result

def main (args : List String) : IO Unit := do
  let (dir, n, k, stride, mode) ← match args with
    | [dir, n, k, stride] => pure (dir, n, k, stride, "all")
    | [dir, n, k, stride, mode] => pure (dir, n, k, stride, mode)
    | _ => throw (IO.userError "expected directory, vertices, target, stride and optional test mode")
  let dir := System.FilePath.mk dir
  let vertices := n.toNat!
  let stride := stride.toNat!
  let raw ← IO.FS.readBinFile (dir / "ranked.bin")
  let tree ← IO.FS.readBinFile (dir / "tree.bin")
  unless raw.size == vertices * stride do
    throw (IO.userError "wrong row file length")
  let rows := readRows raw stride vertices
  let k := k.toNat!
  let tests := [
    ("truncated", tree.data.pop),
    ("trailing", tree.data.push 1),
    ("illegal root", tree.data.set! 0 2),
    ("false root leaf", tree.data.set! 0 0),
    ("false child leaf", tree.data.set! 1 0)]
  if mode == "all" then
    let good := replayFile (row rows) 15 vertices tree.data k
    IO.println s!"vertices={vertices} target={k} input={tree.size} replay={repr good}"
    unless good == some tree.size do throw (IO.userError "replay failed")
  let selected := if mode == "early" then tests.drop 2
                  else if mode == "all" then tests
                  else tests.filter (fun pair => pair.1 == mode)
  if selected.isEmpty then throw (IO.userError s!"unknown test mode {mode}")
  for (label, data) in selected do
      let result := replayFile (row rows) 15 vertices data k
      IO.println s!"{label}: {repr result}"
      unless result.isNone do throw (IO.userError s!"accepted {label}")
