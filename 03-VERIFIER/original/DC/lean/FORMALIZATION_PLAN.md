# Lean formalization plan and current gap

## Target

The formal target is not merely to re-state the five numerical conclusions.
The final Lean development must prove, with no sorry and no user-declared
axioms, the five equalities:

- M 12 3 = 12
- M 12 4 = 6
- M 13 4 = 7
- M 14 5 = 6
- M 15 5 = 7

The mathematical definitions in Core.lean use order-preserving embeddings
Fin k -> Fin n to represent retained positions.

## Required proof layers

1. **Deletion-ball semantics**
   - Prove that the embedding definition enumerates exactly the length-k
     subsequences.
   - Prove that disjoint length-(n-t) deletion balls characterize correction
     after at most t deletions.

2. **Normalization**
   - Formalize the constant-word replacement lemma.
   - Prove that when n > 2t, no word can contain both constant subsequences
     of length n-t.
   - Derive the existence of an optimal normalized code containing 0^n
     and 1^n.

3. **Graph reduction**
   - Define distinct residual deletion balls as vertices.
   - Define adjacency by disjointness.
   - Prove M_t(n) = 2 + cliqueNumber(G_{n,t}) for n > 2t.

4. **Certificate checker**
   - Formalize the bitset graph representation.
   - Formalize the deterministic greedy-colour schedule.
   - Define the prefix proof-tree format stored in certificate/*.bin.
   - Prove checker soundness: an accepted no-clique tree implies that no
     clique of the target size exists.

5. **Finite instances**
   - Connect the candidate-ball arrays to all binary words of the relevant
     lengths, including completeness and deduplication.
   - Import or embed the five binary proof trees.
   - Prove each tree is accepted by the Lean checker.
   - Conclude the five exact optimum theorems.

6. **Audit**
   - Build the entire project.
   - Print the axioms of each main theorem.
   - Confirm there is no sorryAx and no user-declared axiom.
   - Run lake check on a supported environment.

## Current status

Core.lean currently contains the finite-word, increasing-position,
subsequence, deletion-ball, code-condition definitions, a constant-output
uniqueness lemma, and the arithmetic inequality used in normalization.

The Python binary proof trees are exported. The Python checker has verified
all five trees, including the 1,990,243-node (12,3) tree.

The Lean checker, its soundness theorem, the graph-reduction theorem, and
the five final theorem instances are not yet written or compiled. Therefore
the exact optimum statements are not yet Lean-verified. This status is
deliberate: no sorry, fake theorem, or unverified axiom is being used to
make the project appear complete.
