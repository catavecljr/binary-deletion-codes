module


public import BinaryDeletionFormalization.BD01Model
public import BinaryDeletionFormalization.CliqueSplit
public import BinaryDeletionFormalization.WordTable
public import BinaryDeletionFormalization.RankTable
public import BinaryDeletionFormalization.BallTable
public import BinaryDeletionFormalization.OwnerTable
public import BinaryDeletionFormalization.EdgeTable

@[expose] public section

namespace BinaryDeletion.BD01

open CliqueSearch

def model : Model where
  size := 3498
  word := wordTable.get
  rank := rankTable.get
  ball := ballTable.get
  owner := ownerTable.get
  row := edgeTable.get

def rootTodo : Nat := 34095662645961254573309654710306546409444461920197123402288270058805038776897822872914402289782666444017241115809263468983372921947996084214845884425886759542458299642706299684091638912134462854022881963823715605429486430265071600796717609097589452505194599590474307414866623854453774015121074540030697987685509365612025552646906450930500626111090674917584576849158609419207450699425921638640365187858679959088569733701472699528016112214928782123171241056218992885099759264327175665427624977931212860851492350200110656021010913152029059611282039676260431120678528688028122103588031898724004527801156080078714115217063685919288809359011691132951653229250279152673168369284939668709377107183308166710897017351212997933687063161590193678490670486859660148251256433483808205121902280113057225323163282989151357061311572387720165165027341710282883112060057102450982989161612283230453472429281149017923650650505822808177935642410631996375474853655593548729053265509227249581948927

def topCheck (v : Nat) : Bool :=
  if Has rootTodo v then
    check model.row model.size 10 (branchPool model.row (allVertices model) rootTodo v)
  else true

theorem scan_join (p : Nat → Bool) (a b start : Nat) :
    scan p (a + b) start = (scan p a start && scan p b (start + a)) := by
  induction a generalizing start with
  | zero => simp [scan]
  | succ a ih =>
    rw [Nat.succ_add]
    simp only [scan]
    rw [ih (start + 1), Bool.and_assoc]
    have h : start + 1 + a = start + (a + 1) := by omega
    rw [h]

theorem combine {p : Nat → Bool} {a b start : Nat}
    (h₁ : scan p a start = true) (h₂ : scan p b (start + a) = true) :
    scan p (a + b) start = true := by
  rw [scan_join, h₁, h₂]
  rfl

theorem upper_from_top (hm : Valid model)
    (hs : scan topCheck model.size 0 = true)
    (ht : rootTodo = uncovered model.row model.size 10 (allVertices model)) :
    NoBallClique 12 3 11 := by
  apply noBallClique_of_search hm
  apply split_sound model.row model.size 10 (allVertices model) rootTodo ht
  intro v hv ht' C hC hc
  have h := scan_at hs (Nat.zero_le v) (by simpa using (has_allVertices model v).mp hv)
  rw [topCheck, ite_eq_left ht'] at h
  exact check_sound _ _ _ _ _ h hC hc

end BinaryDeletion.BD01
