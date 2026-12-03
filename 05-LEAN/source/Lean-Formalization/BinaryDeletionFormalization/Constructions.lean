module
public import BinaryDeletionFormalization.Definitions

@[expose] public section

namespace BinaryDeletion

/-- The verifier-order list for the twelve-word (12,3) construction. -/
def code12_3Words : List (Word 12) :=
  [ wordFromNat 12 0, wordFromNat 12 4095, wordFromNat 12 15,
    wordFromNat 12 255, wordFromNat 12 3840, wordFromNat 12 4080,
    wordFromNat 12 240, wordFromNat 12 3855, wordFromNat 12 780,
    wordFromNat 12 2197, wordFromNat 12 3315, wordFromNat 12 1390 ]

/-- The twelve-word construction for (n,t)=(12,3). -/
def code12_3 : Finset (Word 12) := code12_3Words.toFinset

/-- The verifier-order list for the six-word (12,4) construction. -/
def code12_4Words : List (Word 12) :=
  [ wordFromNat 12 0, wordFromNat 12 4095, wordFromNat 12 31,
    wordFromNat 12 3968, wordFromNat 12 956, wordFromNat 12 2645 ]

/-- The six-word construction for (n,t)=(12,4). -/
def code12_4 : Finset (Word 12) := code12_4Words.toFinset

/-- The verifier-order list for the seven-word (13,4) construction. -/
def code13_4Words : List (Word 13) :=
  [ wordFromNat 13 0, wordFromNat 13 8191, wordFromNat 13 31,
    wordFromNat 13 7936, wordFromNat 13 1020, wordFromNat 13 7255,
    wordFromNat 13 2728 ]

/-- The seven-word construction for (n,t)=(13,4). -/
def code13_4 : Finset (Word 13) := code13_4Words.toFinset

/-- The verifier-order list for the six-word (14,5) construction. -/
def code14_5Words : List (Word 14) :=
  [ wordFromNat 14 0, wordFromNat 14 16383, wordFromNat 14 12303,
    wordFromNat 14 16320, wordFromNat 14 1011, wordFromNat 14 10922 ]

/-- The six-word construction for (n,t)=(14,5). -/
def code14_5 : Finset (Word 14) := code14_5Words.toFinset

/-- The verifier-order list for the seven-word (15,5) construction. -/
def code15_5Words : List (Word 15) :=
  [ wordFromNat 15 0, wordFromNat 15 32767, wordFromNat 15 63,
    wordFromNat 15 32256, wordFromNat 15 4088, wordFromNat 15 29127,
    wordFromNat 15 10922 ]

/-- The seven-word construction for (n,t)=(15,5). -/
def code15_5 : Finset (Word 15) := code15_5Words.toFinset

end BinaryDeletion
