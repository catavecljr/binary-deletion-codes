# Four arbitrary words on seven, eight or nine letters

For a trial length choose a row maximizing the number of letters it uses four times. Permute the alphabet by nonincreasing multiplicity in that row and by first occurrence within each nonempty tie. Each possible anchor partition is a separate decision. The other three rows have arbitrary positions and symbols subject to the multiplicity cap and the anchor maximum.

Deleting a set S of one or two letters leaves a code on at most q−|S| letters after truncating all four residual words to the shortest length. Hence some row loses at least n−U(q−|S|) symbols. The input upper bounds U(5),U(6),U(7),U(8) are 15,18,21,24. Only the required smaller alphabets enter each decision.

The six one-way prefix recurrences propagate every actual match up to length five. For a legal sequence the assignment given by the true LCS thresholds satisfies every clause. A satisfying assignment yields the actual words, independently checked by ordinary dynamic programming and the matching-position increasing-subsequence algorithm. A refutation covers its complete anchor partition. Only refutations of every partition give a general upper bound. Timeouts retain their exact partition.
