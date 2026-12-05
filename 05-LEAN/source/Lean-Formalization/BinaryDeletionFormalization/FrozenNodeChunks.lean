module

public import BinaryDeletionFormalization.FrozenTree

@[expose] public section

namespace BinaryDeletion.FrozenTree.Chunks

/-- The required children, in exactly the frozen preorder. -/
def branchOrder (row : Nat → Nat) (k : Nat) (pool : List Nat) : Option (List Nat) :=
  (layers row pool.length pool).map (fun cols => (cols.drop k).flatten.reverse)

theorem branchNode {row : Nat → Nat} {bytes : Array UInt8} {k start finish : Nat}
    {pool vertices : List Nat} (tag : bytes[start]? = some 1)
    (size : k + 1 ≤ pool.length) (positive : k ≠ 0)
    (order : branchOrder row k pool = some vertices)
    (children : visits row (node row bytes k) (cutoff row k) vertices pool (start + 1) = some finish) :
    node row bytes (k + 1) pool start = some finish := by
  cases hl : layers row pool.length pool with
  | none => simp [branchOrder, hl] at order
  | some cols =>
    have he : (cols.drop k).flatten.reverse = vertices := by simpa [branchOrder, hl] using order
    simpa [node, tag, Nat.not_lt.mpr size, positive, hl, he] using children

theorem cardNode {row : Nat → Nat} {bytes : Array UInt8} {k start : Nat} {pool : List Nat}
    (tag : bytes[start]? = some 0) (small : pool.length < k + 1) :
    node row bytes (k + 1) pool start = some (start + 1) := by simp [node, tag, small]

theorem endVisits {row : Nat → Nat} {child : List Nat → Nat → Option Nat}
    {stop : List Nat → Bool} {pool : List Nat} {pos : Nat}
    (hc : stop pool = true) : visits row child stop [] pool pos = some pos := by
  simp [visits, hc]

theorem stepVisit {row : Nat → Nat} {child : List Nat → Nat → Option Nat}
    {stop : List Nat → Bool} {pool childPool restPool vs : List Nat} {v pos next finish : Nat}
    (poolEq : pool.filter (fun w => (row v).testBit w) = childPool)
    (subtree : child childPool pos = some next)
    (removal : pool.filter (fun w => w != v) = restPool)
    (tail : visits row child stop vs restPool next = some finish) :
    visits row child stop (v :: vs) pool pos = some finish := by
  simpa [visits, poolEq, subtree, removal] using tail

theorem complete {row : Nat → Nat} {bytes : Array UInt8} {size k finish : Nat}
    (root : node row bytes k (List.range size) 0 = some finish) (eof : finish = bytes.size) :
    replayIndexed row size k bytes = some finish := by
  simp [replayIndexed, root, eof]

end BinaryDeletion.FrozenTree.Chunks
