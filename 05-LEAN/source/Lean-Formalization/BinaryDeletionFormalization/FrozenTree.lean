module

public import BinaryDeletionFormalization.CliqueSearch

@[expose] public section

namespace BinaryDeletion.FrozenTree

open CliqueSearch

/-- The first available vertex in the ordered list starts the next colour.
Vertices blocked by this class remain in their original order for later classes. -/
def layer (row : Nat → Nat) : Nat → List Nat → List Nat × List Nat
  | _, [] => ([], [])
  | blocked, v :: vs =>
    if blocked.testBit v then
      let rest := layer row blocked vs
      (rest.1, v :: rest.2)
    else
      let rest := layer row (blocked ||| row v) vs
      (v :: rest.1, rest.2)

def layers (row : Nat → Nat) : Nat → List Nat → Option (List (List Nat))
  | _, [] => some []
  | 0, _ :: _ => none
  | fuel + 1, v :: vs => do
    let part := layer row 0 (v :: vs)
    let rest ← layers row fuel part.2
    return part.1 :: rest

/-- Check the terminal colour cutoff on the pool remaining after the required branches. -/
def cutoff (row : Nat → Nat) : Nat → List Nat → Bool
  | 0, pool => pool.isEmpty
  | k + 1, pool => cutoff row k (layer row 0 pool).2

def visits (row : Nat → Nat) (child : List Nat → Nat → Option Nat)
    (stop : List Nat → Bool) : List Nat → List Nat → Nat → Option Nat
  | [], pool, pos => if stop pool then some pos else none
  | v :: vs, pool, pos => do
    let next ← child (pool.filter (fun w => (row v).testBit w)) pos
    visits row child stop vs (pool.filter (fun w => w != v)) next

/-- Each successful node consumes its tag and every scheduled child. The cursor
points at the first byte belonging to the next sibling. Target zero has no proof. -/
def node (row : Nat → Nat) (bytes : Array UInt8) : Nat → List Nat → Nat → Option Nat
  | 0, _, _ => none
  | k + 1, pool, pos => do
    let tag ← bytes[pos]?
    if pool.length < k + 1 then
      if tag == 0 then some (pos + 1) else none
    else if tag == 1 && k != 0 then
      let cols ← layers row pool.length pool
      let branches := ((cols.drop k).flatMap id).reverse
      visits row (node row bytes k) (cutoff row k) branches pool (pos + 1)
    else none

def rowAt (rows : Array Nat) (v : Nat) : Nat := rows[v]?.getD 0

def replay (rows : Array Nat) (target : Nat) (bytes : Array UInt8) : Option Nat := do
  let consumed ← node (rowAt rows) bytes target (List.range rows.size) 0
  if consumed == bytes.size then some consumed else none

theorem replay_consumes {rows : Array Nat} {k consumed : Nat} {bytes : Array UInt8}
    (h : replay rows k bytes = some consumed) : consumed = bytes.size := by
  unfold replay at h
  cases hn : node (rowAt rows) bytes k (List.range rows.size) 0 with
  | none => simp [hn] at h
  | some final =>
    by_cases he : final = bytes.size
    · simpa [hn, he, eq_comm] using h
    · simp [hn, he] at h

end BinaryDeletion.FrozenTree
