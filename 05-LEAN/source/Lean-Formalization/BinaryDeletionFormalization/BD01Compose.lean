module


public import BinaryDeletionFormalization.BD01Certificate
public import BinaryDeletionFormalization.CliqueSplit

@[expose] public section

namespace BinaryDeletion.BD01

open CliqueSearch

def Bound (m : Model) (k p : Nat) : Prop :=
  ∀ C, Covers p C → Clique m.row C → C.card < k

def Checks (m : Model) (k p todo : Nat) (vs : List Nat) : Prop :=
  ∀ v ∈ vs, Bound m k (branchPool m.row p todo v)

theorem treeBound {m : Model} (hm : Valid m) {k p : Nat} {tree : NoCliqueTree}
    (h : checkTree m k p tree = true) : Bound m k p :=
  fun C hc hh => checkTree_sound hm k p tree C h hc hh

theorem checksNil (m : Model) (k p todo : Nat) : Checks m k p todo [] :=
  fun _ h => by simp at h

theorem checksCons {m : Model} {k p todo v : Nat} {vs : List Nat}
    (h : Bound m k (branchPool m.row p todo v)) (hs : Checks m k p todo vs) :
    Checks m k p todo (v :: vs) := by
  intro i hi
  rcases List.mem_cons.mp hi with rfl | hi
  · exact h
  · exact hs i hi

theorem checksAppend {m : Model} {k p todo : Nat} {xs ys : List Nat}
    (hX : Checks m k p todo xs) (hY : Checks m k p todo ys) :
    Checks m k p todo (xs ++ ys) := by
  intro i hi
  rcases List.mem_append.mp hi with h | h
  · exact hX i h
  · exact hY i h

theorem boundFromChildren {m : Model} (hm : Valid m) {p todo k : Nat}
    {classes : List Colour} (hLength : classes.length ≤ k)
    (hValid : classes.all (colourOK m) = true)
    (hCovered : diff (diff p todo) (coloursMask m classes) = 0)
    {vs : List Nat} (hTodo : verticesMask vs = todo) (hBranches : Checks m k p todo vs) :
    Bound m (k+1) p := by
  apply split_of_bound m.row k p todo
  · intro C hp hc havoid
    have hC : Covers (coloursMask m classes) C := by
      intro i hi
      by_contra he
      have hz : Has (diff (diff p todo) (coloursMask m classes)) i :=
        has_diff.mpr ⟨has_diff.mpr ⟨hp i hi, havoid i hi⟩, he⟩
      rw [hCovered] at hz
      simp [Has] at hz
    exact (colours_card m hm classes C hValid hC hc).trans hLength
  · intro v _ hv
    exact hBranches v ((has_verticesMask vs v).mp (hTodo.symm ▸ hv))

end BinaryDeletion.BD01
