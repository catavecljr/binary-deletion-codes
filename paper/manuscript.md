# Five Exact Optima for Short Binary Deletion-Correcting Codes

**Review manuscript — 3 December 2026**

## Abstract

Let \(M_t(n)\) be the largest cardinality of a binary code of length \(n\) that uniquely corrects up to \(t\) deletions. We determine five finite values that were left as intervals in the reference tables examined here:
\[
M_3(12)=12,\quad M_4(12)=6,\quad M_4(13)=7,\quad
M_5(14)=6,\quad M_5(15)=7.
\]
For each parameter pair, we give an explicit code attaining the stated value. For the upper bounds, we use the fact that an optimal code may be normalized to contain both constant words. After removing these two words, the problem becomes a maximum-clique problem in a graph whose vertices are distinct deletion balls and whose edges join disjoint balls. We construct this graph exactly and rule out a clique one larger than the claimed residual size by a greedy-colouring branch-and-bound search. The search is finite, deterministic, uses exact integer bitsets, and is independently reproduced by a second implementation that enumerates retained-position combinations directly. The paper includes graph fingerprints, explicit witnesses, and instructions for replaying the certificates.

**Keywords:** deletion-correcting codes; binary codes; subsequences; maximum clique; exact computation; reproducible proof.

---

## 1. Introduction

A deletion channel removes symbols from a transmitted word without revealing their positions. Unlike substitutions, deletions shift the remaining symbols and therefore create a synchronization problem. For a fixed word length and deletion budget, a basic extremal question asks for the largest code in which distinct codewords cannot produce the same received word.

Write \(M_t(n)\) for the maximum cardinality of a subset \(C\subseteq\{0,1\}^n\) such that the transmitted codeword is uniquely determined after at most \(t\) deletions.

The following entries record the intervals in the two comparison tables. Section 9 gives an additional upper bound for the second row.

| \(n\) | \(t\) | Interval in cited table | Value proved here |
|---:|---:|---:|---:|
| 12 | 3 | 12–16 | 12 |
| 12 | 4 | 6–10 | 6 |
| 13 | 4 | 6–14 | 7 |
| 14 | 5 | 5–10 | 6 |
| 15 | 5 | 6–14 | 7 |

The interval for \((n,t)=(12,3)\) is reported by Weindel and Heckel in their 2026 study of LLM-guided search for deletion-correcting codes. The other four intervals appear in Kolev's table of known binary deletion-code bounds. We provide a certificate for each exact value. These table entries alone do not establish a priority claim.

The contribution is finite and exact: five extremal values, explicit witnesses, and reproducible exhaustive upper-bound searches. We do not claim a new asymptotic bound or a new general coding-theoretic construction. The graph reduction and greedy-colouring search use established ideas; the evidence consists of explicit witnesses and independently checkable upper bounds.

## 2. Definitions and the deletion-ball criterion

For a binary word \(w\in\{0,1\}^n\), let
\[
D_t(w)=\{u\in\{0,1\}^{n-t}:u\text{ is a subsequence of }w\}.
\]
Equivalently, \(D_t(w)\) is the set of words obtained by retaining exactly \(n-t\) positions of \(w\), in their original order.

A code \(C\subseteq\{0,1\}^n\) corrects up to \(t\) deletions if and only if
\[
D_t(x)\cap D_t(y)=\varnothing
\qquad\text{for all distinct }x,y\in C. \tag{2.1}
\]

The forward implication is immediate: a common output of length \(n-t\) would be a received word compatible with two codewords. Conversely, suppose that two codewords have a common output after \(s\le t\) deletions. Delete a further \(t-s\) symbols from that common output. The resulting word has length \(n-t\) and belongs to both deletion balls, contradicting (2.1). Thus checking exactly \(t\) deletions suffices to guarantee correction after fewer deletions as well.

For fixed \(n,t\), the extremal quantity is
\[
M_t(n)=\max\{|C|:C\subseteq\{0,1\}^n
\text{ and (2.1) holds}\}.
\]

## 3. Normalization and reduction to a maximum clique

All five parameter pairs satisfy \(n>2t\). We first show that an optimal code may be assumed to contain both constant words.

### Lemma 3.1 (constant-word normalization)

Suppose \(n>2t\). There exists an optimal binary \(t\)-deletion-correcting code of length \(n\) containing \(0^n\) and \(1^n\).

**Proof.** Fix \(a\in\{0,1\}\). At most one codeword \(w\) in a deletion-correcting code can contain \(a^{n-t}\) as a subsequence, because two such codewords would have the common deletion output \(a^{n-t}\).

If such a codeword \(w\) exists, replace it by \(a^n\). The deletion ball of \(a^n\) is the singleton \(\{a^{n-t}\}\), and by uniqueness this output belongs to no other codeword's deletion ball. The replacement therefore preserves the code size and the deletion-correcting property. If no codeword contains \(a^{n-t}\), then \(a^n\) can be added, contradicting maximality. Hence an optimal code can be chosen to contain \(a^n\).

It remains to perform this for both symbols. A length-\(n\) word cannot contain both \(0^{n-t}\) and \(1^{n-t}\), because that would require at least \(2(n-t)>n\) positions. Thus the two normalization operations cannot act on the same codeword, and each preserves the other constant word. \(\square\)

Let \(k=n-t\). Consider all distinct deletion balls \(D_t(w)\) that avoid both constant outputs \(0^k\) and \(1^k\). Construct a simple graph \(G_{n,t}\) as follows:

- each distinct such deletion ball is one vertex;
- two vertices are adjacent precisely when their corresponding deletion balls are disjoint.

Equal deletion balls are represented by a single vertex. This is legitimate because a code can contain at most one word with any given nonempty deletion ball.

### Theorem 3.2 (clique reduction)

For \(n>2t\),
\[
M_t(n)=2+\omega(G_{n,t}),
\]
where \(\omega(G)\) denotes the clique number of \(G\).

**Proof.** By Lemma 3.1, an optimal code can be chosen to contain \(0^n\) and \(1^n\). Every other codeword has a deletion ball avoiding \(0^k\) and \(1^k\), since otherwise its deletion ball would intersect that of one of the constant codewords. The residual codewords therefore determine distinct vertices of \(G_{n,t}\), and pairwise disjointness of their deletion balls says exactly that these vertices form a clique. Hence \(M_t(n)\le 2+\omega(G_{n,t})\).

Conversely, any clique in \(G_{n,t}\) gives a family of pairwise disjoint residual deletion balls. Choose one representative word for each vertex and adjoin \(0^n\) and \(1^n\). The residual balls avoid the two constant outputs, and the two constant balls are distinct because \(n>2t\). The resulting code is deletion-correcting and has two more codewords than the clique. Thus \(M_t(n)\ge 2+\omega(G_{n,t})\). \(\square\)

Consequently, to prove \(M_t(n)=m\), it suffices to:

1. exhibit \(m\) codewords whose deletion balls are pairwise disjoint; and
2. prove that \(G_{n,t}\) has no clique of size \(m-1\).

The first task is a direct finite check. The second is an exact graph search.

## 4. Explicit constructions

The following table gives the witnesses used for the lower bounds. The empty word is not involved: all codewords have the prescribed common length.

| \((n,t)\) | Code size | Codewords |
|---|---:|---|
| (12,3) | 12 | listed in Appendix A |
| (12,4) | 6 | listed in Appendix A |
| (13,4) | 7 | listed in Appendix A |
| (14,5) | 6 | listed in Appendix A |
| (15,5) | 7 | listed in Appendix A |

For each witness, the verifier enumerates every choice of \(n-t\) retained positions. It converts the resulting subsequence to its binary integer encoding and checks that no output is shared by two distinct codewords. This is an exact set-disjointness test; no floating-point arithmetic or probabilistic test is used.

The number of distinct outputs across all codewords in the five witnesses is respectively 230, 184, 217, 434, and 756. These totals are recorded as consistency checks in the computation certificates; the proof relies on pairwise disjointness, not on the totals alone.

## 5. Exact construction of the compatibility graph

For a binary word \(w\), let \(B_j(w)\) be the set of its distinct subsequences of length \(j\). If \(a\in\{0,1\}\) and \(w\) is a suffix, then
\[
B_0(w)=\{\varepsilon\},\qquad
B_j(aw)=B_j(w)\cup\{av:v\in B_{j-1}(w)\}
\quad(j\ge1). \tag{5.1}
\]
The first term drops the leading symbol; the second retains it. A request for more retained symbols than the word contains gives the empty set.

For a fixed \(k=n-t\), each length-\(k\) binary output is indexed by its binary integer value in \(\{0,\ldots,2^k-1\}\). A deletion ball is represented by a bitset with bit \(r\) set precisely when output \(r\) occurs. This representation makes equality and intersection exact integer operations.

The candidate graph is generated in three steps:

1. enumerate all \(2^n\) input words and compute their length-\(k\) deletion-ball bitsets;
2. discard every ball containing either constant output and deduplicate equal bitsets;
3. connect two remaining vertices exactly when their bitsets have zero bitwise intersection.

For graph construction, an inverted index is used. For each output \(r\), store the bitset of vertices whose deletion balls contain \(r\). The conflict bitset of a vertex is the union of the owner bitsets of its outputs; its neighbors are the complement of that conflict set within the finite vertex universe.

All of these operations are exact. In particular, the graph is not sampled, approximated, or inferred from a heuristic.

## 6. Exact clique decision

To rule out a clique of target size \(q=m-1\), the search is applied to the compatibility graph.

At each search node, let \(S\) be the currently available vertex set. A deterministic greedy proper colouring partitions \(S\) into independent colour classes. A clique can contain at most one vertex from each class. Moreover, the search schedule orders vertices by nondecreasing colour, so every prefix ending at a vertex of colour \(c\) has clique number at most \(c\).

The search processes this schedule in reverse. For a vertex \(v\), it branches on cliques that contain \(v\) and whose other vertices are still available neighbors of \(v\). The recursive target decreases from \(q\) to \(q-1\). Once the current prefix has colour bound below the target, the branch is impossible and the remaining prefix is pruned.

This is exhaustive: every nonempty clique has a unique last vertex in the fixed schedule. The branch corresponding to that vertex considers exactly its still-available earlier neighbors. Thus every possible clique is either found in one branch or excluded by a valid colouring bound. A node is also rejected when it has fewer available vertices than the requested clique size.

The search uses no heuristic acceptance rule. Greedy colouring is used only as an upper bound, and all branches not ruled out by that bound are explored.

For each parameter pair, the decision target is \(m-1\). A clique of that size, together with the two constant words, would give a code of size \(m+1\), contradicting the claimed optimum.

## 7. Computational results and fingerprints

The independent implementation uses direct enumeration of retained-position combinations, rather than recurrence (5.1), to generate deletion balls. It then builds the compatibility graph and performs the same mathematically justified exact clique decision. A cross-check compares the full sorted candidate-ball lists and the full adjacency lists produced by the submitted recurrence implementation and the independent combinations implementation.

| \((n,t)\) | Claimed \(M_t(n)\) | Vertices | Edges | Target | Calls |
|---|---:|---:|---:|---:|---:|
| (12,3) | 12 | 3,498 | 2,378,777 | 11 | 1,990,243 |
| (12,4) | 6 | 2,508 | 206,666 | 5 | 75 |
| (13,4) | 7 | 6,006 | 2,207,322 | 6 | 9,548 |
| (14,5) | 6 | 9,438 | 1,200,868 | 5 | 48 |
| (15,5) | 7 | 22,880 | 14,073,711 | 6 | 2,668 |

The adjacency fingerprints below are SHA-256 hashes of the complete packed adjacency matrices. Vertices are initially ordered by increasing integer deletion-ball bitset. Each adjacency row is packed into a fixed-width little-endian byte string; rows are concatenated in vertex order before hashing.

```
(n,t)   SHA-256 of packed adjacency matrix
(12,3)  d7648fa683533f31344cd7e464404d578ee92f9f6a3479939531c10989fab851
(12,4)  5fa192a5b1a52e5d04e06c1b342232b9430512b95ab423f1b95678c0626b944e
(13,4)  5f3f6ca262f3ff0bee90f2a7e649e918567325d701f90a4583e800a341e66a77
(14,5)  62212d4a279ec1d1fb282883ca0cab762933f40020b79bfebe5a0e1dc71df106
(15,5)  26a7b04adc2fd5466123171f188574449c244708907ad7ac4bac46a5b98dc609
```

### 7.1. Compact no-clique proof trees

For each graph search, we additionally export a compact preorder proof tree. A byte equal to 0 denotes a cardinality-prune leaf. A byte equal to 1 denotes a branch node. At a branch node, the checker recomputes the deterministic reverse greedy-colour schedule and consumes one child proof for every schedule entry whose colour is at least the current target. The first entry with a smaller colour is the terminal, valid colouring prune. Thus the child count is recomputed from the graph and search state rather than trusted from the certificate file.

The candidate deletion-ball bitsets are stored separately as fixed-width little-endian records. The checker reconstructs the complete graph, checks the candidate-ball and adjacency fingerprints, then consumes the entire proof tree. It rejects a truncated tree, unused trailing bytes, an invalid tag, a missing colour cutoff, or any graph/hash mismatch.

```
(n,t)        Bytes  SHA-256 of proof tree
(12,3)  1,990,243  9413e72ddf4bf5a0f8e9a0bcbbde3a5ce75dbfd91c390423ab6b4fc5afa74100
(12,4)         75  d67717c08947c9234faf18674a322d0ef4328bb90d6b2ef54933fd2cafb08d7c
(13,4)      9,548  46d379231dcb27bde6a76d4ee080ab6d581512742d15f08f764bee4cabf11825
(14,5)         48  5bf90435cd45d0475cbb0ace7e7e3a672ed2a3a4984ad3e8624d8878725a9c2e
(15,5)      2,668  560f88b2baea2afdac882fedc0b7626277f7cd6b5a92b1d4b85846779e24616d
```

The direct-combinations implementation and the submitted recurrence implementation produced identical candidate-ball lists and identical adjacency lists in all five cases. Their clique searches returned the same decision and recursive-call count in all five cases. The independent witness checker also confirmed pairwise disjoint deletion balls for every construction. The Python proof-tree checker accepted all five exported trees, including the 1,990,243-node tree for (12,3). The Lean development checks structured certificates in theorem-specific modules. The archived Python byte stream and the data consumed by these modules have different formats. Verification of the structured inputs establishes no correspondence between their encodings.

These records make the computations reproducible and detect accidental changes in candidate ordering, bit encoding, graph construction, or search behavior. The hashes are fingerprints, not substitutes for the mathematical proof of search completeness given in Section 6.

## 8. Main theorem

### Theorem 8.1

The five exact binary deletion-code optima are
\[
\boxed{
M_3(12)=12,\quad
M_4(12)=6,\quad
M_4(13)=7,\quad
M_5(14)=6,\quad
M_5(15)=7.
}
\]

**Proof.** The explicit constructions in Appendix A have the stated sizes and pass the exact pairwise deletion-ball disjointness check, so they give the five lower bounds. For each parameter pair, \(n>2t\), and Theorem 3.2 applies. The exact clique searches reported in Section 7 rule out a clique of size one less than the corresponding claimed optimum. By Theorem 3.2, this rules out any code one larger than the witness. The lower and upper bounds coincide in all five cases. \(\square\)

## 9. Scope, limitations, and priority

The results are finite exact determinations. They do not imply an asymptotic formula for \(M_t(n)\), classify all optimal codes, or establish uniqueness up to equivalence. The graph-search method is tailored to the five parameter pairs and is not claimed to scale to arbitrary \(n,t\).

The variable-length binary insertion–deletion table maintained by Houghten gives \(D_2(12,10)=7\) [3]. For length-12 words, four-deletion correction implies insertion–deletion distance at least ten, since this distance is twice twelve minus twice the longest common subsequence length. Adjoining the empty word to any such fixed-length code gives a variable-length code with minimum distance at least ten: its distance from each original word is twelve. Thus \(M_4(12)+1\leq 7\). The six-word construction in Appendix A attains this earlier upper bound. This deduction uses the variable-length insertion–deletion table. Substitution-inclusive edit-distance tables have a different metric.

The lower and upper bounds in Landjev and Haralambiev [4, pp. 20, 24] give the intervals 10–22, 5–10, 5–14, 5–10 and 5–14 for the five parameter pairs in the order of Section 1. Each of these intervals is strict. The 2015 thesis cited as the source for Kolev's Table 1 remains to be examined. Our independent certificates and explicit constructions support the stated values. Historical priority requires separate review.

### 9.1. Reproduction and proof scope

From a clean candidate checkout, run the following on a Linux runner.

```bash
python3 -B 03-VERIFIER/independent/audit.py
python3 -B -m pytest -q 03-VERIFIER/original/DC/verifier/test_verifier.py
```

The first command processes all five archived byte trees. The Lean job separately builds the exact-theorem modules and records their types and axiom dependencies. It uses structured certificates. BD-02 and BD-04 use integer weights on deletion outputs to bound disjoint packings. BD-03 and BD-05 use branching and colouring certificates for the residual graph. The archive binds each job's evidence to the Git commit in its receipt. The v1.0.0 acceptance decision also requires Lean to bind and consume each original byte stream and derive its no-clique result, either by direct decoding or by a kernel-checked conversion. The reproducibility guide in the distribution describes the input files, commands, package contents and digest checks.

## References

1. F. Weindel and R. Heckel, “LLM-Guided Search for Deletion-Correcting Codes,” arXiv:2504.00613v2, 5 June 2026. https://arxiv.org/abs/2504.00613
2. E. Kolev, “Optimal Binary \(t\)-Deletion-Correcting Codes,” *Mathematics and Education in Mathematics*, Proceedings of the Forty Fifth Spring Conference of the Union of Bulgarian Mathematicians, Pleven, 2016, pp. 135–139. https://www.math.bas.bg/~smb/2016_PK/tom_2016/pdf/135-139.pdf
3. S. Baker, R. Flack and S. Houghten, “Optimal Variable-Length Insertion-Deletion Correcting Codes and Edit Metric Codes,” *Congressus Numerantium* 186, pp. 65–80. [Author's binary insertion–deletion table, row 12, column 10](https://www.cosc.brocku.ca/~shoughten/insdel.html).
4. I. Landjev and K. Haralambiev, “On Multiple Deletion Codes,” *Serdica Journal of Computing* 1(1), 13–26 (2007). [Journal article and tables, pp. 20 and 24](https://serdica-comp.math.bas.bg/index.php/serdicajcomputing/article/download/sjc.2007.1.13-26/pdf).

---

## Appendix A. Explicit codewords

Each block lists the codewords for one parameter pair.

### A.1. Length 12, three deletions; size 12

```
000000000000   111111111111   000000001111
000011111111   111100000000   111111110000
000011110000   111100001111   001100001100
100010010101   110011110011   010101101110
```

### A.2. Length 12, four deletions; size 6

```
000000000000   111111111111   000000011111
111110000000   001110111100   101001010101
```

### A.3. Length 13, four deletions; size 7

```
0000000000000   1111111111111   0000000011111
1111100000000   0001111111100   1110001010111
0101010101000
```

### A.4. Length 14, five deletions; size 6

```
00000000000000   11111111111111   11000000001111
11111111000000   00001111110011   10101010101010
```

### A.5. Length 15, five deletions; size 7

```
000000000000000   111111111111111   000000000111111
111111000000000   000111111111000   111000111000111
010101010101010
```
