# Five exact optima for short binary deletion-correcting codes

Let \(M_t(n)\) denote the largest number of length-\(n\) binary codewords from
which the transmitted word can always be identified after up to \(t\) bits
are deleted. The finite values established here are

| Word length \(n\) | Deletions \(t\) | Previously published interval located | Exact value |
| ---: | ---: | ---: | ---: |
| 12 | 3 | 12–16 [1] | **12** |
| 12 | 4 | 6–10 [2] | **6** |
| 13 | 4 | 6–14 [2] | **7** |
| 14 | 5 | 5–10 [2] | **6** |
| 15 | 5 | 6–14 [2] | **7** |

The length-12, three-deletion case gives an exact design limit for any
12-bit block that must survive the loss of three bits at unknown positions.
It can encode twelve distinct messages with zero ambiguity under that error
model. The exact values give benchmarks for code construction and for
algorithms that recover from synchronization errors.

Weindel and Heckel [1] report the interval for the three-deletion case in
June 2026. Kolev [2] reports the intervals for the four- and five-deletion
cases, whose lengths are \(2t+4\) or \(2t+5\). Kolev's separate exact theorem
applies to length \(2t+3\) [3]. A targeted literature search through
December 3, 2026 found no prior exact determination of the five values
in the table.

## Reproduce

Run the verifier with Python 3.10 or later. It uses the standard library
and integer arithmetic. Run the first command to verify just the
three-deletion result, or the second to verify every value.

    python verify_deletion_optima.py --case 12 3
    python verify_deletion_optima.py

Each run validates the listed codewords by explicitly enumerating their
deletion outputs and establishes the upper bound by exhaustive search
with proven pruning. Any overlap in a listed construction, or any clique
large enough to exceed the asserted optimum, causes the verifier to fail.
The source contains all of the witnesses and the search logic.

## Proof

Write \(D_t(w)\) for the set of length-\((n-t)\) subsequences of the binary
word \(w\). A code corrects \(t\) deletions exactly when its sets \(D_t(w)\)
are pairwise disjoint. This also guarantees correction after fewer deletions,
since a shared longer output could be shortened to obtain a shared output
of length \(n-t\).

### 1. Lower bounds

The script lists a code of the asserted cardinality for every case. To check
a codeword \(w\), the verifier enumerates all \(\binom{n}{n-t}\) sets of kept
positions and collects the resulting strings. It rejects a construction if
any resulting string appears for two different listed codewords. The code
for the length-12, three-deletion case is

    000000000000  000000001111  000011110000  000011111111
    001100001100  010101101110  100010010101  110011110011
    111100000000  111100001111  111111110000  111111111111

### 2. Reduction to a clique

One may assume that an optimal code includes \(0^n\) and \(1^n\), as in
[2]. For either bit \(a\), at most one codeword has \(a^{n-t}\) in its
deletion ball. If one does, replace that codeword by \(a^n\). Its only
output is \(a^{n-t}\), so this preserves pairwise disjointness and
cardinality. If none does, \(a^n\) could be added, contradicting
maximal cardinality. The replacements for 0 and 1 preserve each other.

Remove the two constants and exclude every candidate whose deletion ball
contains either constant output. For each distinct remaining ball create
one vertex, and connect vertices precisely when their balls are disjoint.
Equal balls are nonempty, so at most one word with a given ball can be
chosen. Conversely, a clique gives pairwise disjoint balls and hence gives
one allowable codeword per ball. Therefore \(M_t(n)=2+\omega(G)\), where
\(\omega(G)\) is the largest clique size in this graph.

### 3. Exact construction and clique decision

For every input word \(w\) and each retained length \(j\), the verifier
constructs its subsequence set \(B_j(w)\). It starts with the empty word and
uses the recurrence
\[
B_j(aw) = B_j(w) \cup \{av \mid v\in B_{j-1}(w)\}
\]
for \(j\ge1\), where \(a\) is a bit. The first term drops the leading bit,
and the second keeps it. The set for \(j=0\) contains just the empty word.
A request to retain more bits than the word contains gives the empty set.
Subsequences are represented as integer-indexed bits, so the adjacency
test depends only on exact set disjointness.

The decision algorithm asks whether the residual graph has a clique of
size \(m-1\), where \(m\) is the asserted total optimum in the table.
Such a clique would combine with the two constant words to give a code of
size \(m+1\).

At a search node, a greedy proper coloring orders the current candidates
by increasing color. A prefix ending at color \(c\) can contain a clique
of size at most \(c\), since vertices of any one color are pairwise
nonadjacent. The search processes the order backwards. In the branch for
vertex \(v\), it includes \(v\) and recurses on its neighbors among the
still-unprocessed vertices, reducing the requested size by one. Each
nonempty clique has a unique last vertex in this order, so this exhausts
all possible cliques. If the current prefix has too few colors or too few
vertices, the branch is impossible. The base case with requested size one
is true exactly when a candidate remains. All five nonexistence tests
return false, proving the upper bounds.

## References

1. Franziska Weindel and Reinhard Heckel, *LLM-Guided Search for
   Deletion-Correcting Codes*, Transactions on Machine Learning Research,
   June 2026, Table 2.
   https://arxiv.org/html/2504.00613v2#S5.T2
2. Emil Kolev, *Optimal Binary t-Deletion-Correcting Codes*,
   Mathematics and Education in Mathematics, 2016, pp. 135–139,
   Table 1 and Section 2.
   https://www.math.bas.bg/~smb/2016_PK/tom_2016/pdf/135-139.pdf#page=2
3. Emil Milanov Kolev, *On the cardinality of optimal t-deletion-correcting
   binary codes of length 2t+3*, Global Journal of Pure and Applied Mathematics
   12(1), 2016, pp. 243–251.
   https://www.ripublication.com/gjpam16/gjpamv12n1_20.pdf
