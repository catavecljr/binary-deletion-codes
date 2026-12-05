import FrozenWideEval

namespace BinaryDeletion.FrozenWideBalanced

def diff (p q : Nat) : Nat := p ^^^ (p &&& q)
def single (v : Nat) : Nat := 1 <<< v

def firstWithin : Nat → Nat → Nat
  | 0, _ => 0
  | d+1, p =>
    let half := 2 ^ d
    let low := p % 2 ^ half
    if low = 0 then half + firstWithin d (p >>> half)
    else firstWithin d low

def pick (depth p : Nat) : Nat :=
  if p < 2 ^ (2 ^ depth) then firstWithin depth p else FrozenWideEval.pick depth p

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


end BinaryDeletion.FrozenWideBalanced
