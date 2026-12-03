module


@[expose] public section

namespace BinaryDeletion

/-- A finite table branching on index bits, least significant bit first. -/
inductive NatTable where
  | leaf (value : Nat)
  | node (even odd : NatTable)

def NatTable.get : NatTable → Nat → Nat
  | .leaf value, _ => value
  | .node even odd, i => if i % 2 == 0 then even.get (i / 2) else odd.get (i / 2)

end BinaryDeletion
