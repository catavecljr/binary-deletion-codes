module


public import BinaryDeletionFormalization.BD01Data

@[expose] public section

namespace BinaryDeletion.BD01

/-- Left-to-right table update for the output masks rowAt every kept length.
The input row has one element for each successive length starting rowAt zero. -/
def rowStep (a : Bool) (offset : Nat) : List Nat → List Nat
  | [] => []
  | b :: bs =>
    (bs.headD 0 ||| (b <<< (if a then 2 ^ offset else 0))) :: rowStep a (offset + 1) bs

def ballRow : List Bool → List Nat
  | [] => [1]
  | a :: xs => 1 :: rowStep a 0 (ballRow xs)

def rowAt (row : List Nat) (k : Nat) : Nat := row[k]?.getD 0

theorem rowStep_spec (a : Bool) (offset k : Nat) (row : List Nat) :
    rowAt (rowStep a offset row) k =
      rowAt row (k + 1) ||| (rowAt row k <<< (if a then 2 ^ (offset + k) else 0)) := by
  induction row generalizing offset k with
  | nil => simp [rowStep, rowAt]
  | cons b row ih =>
    cases k with
    | zero =>
      cases row <;> simp [rowStep, rowAt]
    | succ k =>
      simp only [rowStep, rowAt, List.getElem?_cons_succ]
      have h := ih (offset+1) k
      simpa [rowAt, Nat.add_assoc, Nat.add_comm, Nat.add_left_comm] using h

theorem ballRow_spec (xs : List Bool) (k : Nat) :
    rowAt (ballRow xs) k = ballMask xs k := by
  induction xs generalizing k with
  | nil => cases k <;> simp [ballRow, ballMask, rowAt]
  | cons a xs ih =>
    cases k with
    | zero => rfl
    | succ k =>
      change rowAt (rowStep a 0 (ballRow xs)) k = ballMask (a :: xs) (k+1)
      rw [rowStep_spec, ih, ih, ballMask, Nat.zero_add]

def rawBallFast (w : Nat) : Nat :=
  rowAt (ballRow (List.ofFn (wordFromNat 12 w))) 9

theorem rawBallFast_eq (w : Nat) : rawBallFast w = rawBall w := ballRow_spec _ _

def wordsFastOK (m : Model) (i : Nat) : Bool :=
  m.ball i == rawBallFast (m.word i)

theorem wordsFastOK_eq (m : Model) (i : Nat) : wordsFastOK m i = wordsOK m i := by
  simp [wordsFastOK, wordsOK, rawBallFast_eq]

def routeFastOK (m : Model) (i : Nat) : Bool :=
  let b := rawBallFast i
  if b.testBit 0 || b.testBit 511 then true
  else decide (m.rank i < m.size) && m.word (m.rank i) == i

theorem routeFastOK_eq (m : Model) (i : Nat) : routeFastOK m i = routeOK m i := by
  simp [routeFastOK, routeOK, rawBallFast_eq]

end BinaryDeletion.BD01
