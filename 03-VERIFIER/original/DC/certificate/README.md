# Reproducible computation certificates

This directory contains deterministic witness records, candidate-ball bitsets,
and compact no-clique proof trees for the five parameter pairs.

## Files

- case_N_T.json: full computation record, including witness, graph counts,
  SHA-256 fingerprints, and exact-search statistics.
- balls_N_T.bin: sorted distinct candidate deletion-ball bitsets. Each record
  has a fixed width of ceil(2^(N-T)/8) bytes and is little-endian.
- no_clique_tree_N_T.bin: prefix-encoded exhaustive no-clique proof tree.
- proof_tree_N_T.json: metadata and SHA-256 hashes for the two binary files.
- generator_crosscheck.json: equality checks between the submitted recurrence
  generator and the independent retained-position-combinations generator.
- check_tree_N_T.log: output from the proof-tree checker, when run.

## Proof-tree encoding

The tree is traversed in preorder.

- Byte 0: a cardinality-prune leaf. The current candidate set has fewer than
  the requested number of vertices.
- Byte 1: a branch node. The checker recomputes the deterministic reverse
  greedy-colour schedule and recursively consumes one child proof for every
  schedule entry whose colour is at least the current target. The first
  schedule entry with colour below the target is the final valid colour prune.

The child count is therefore not trusted from the file; it is recomputed from
the graph and current search state. The checker rejects a truncated tree,
unused trailing bytes, an invalid tag, a missing colour cutoff, a mismatched
candidate-ball list, or any hash mismatch.

This is a proof-carrying computational certificate for the finite graph
search. The Python checker is a separate validation layer. A Lean theorem
formalizing the checker and verifying all five binary trees is still pending;
until that Lean step compiles, these files should not be described as
kernel-checked certificates.

## Reproduce

From the project root:

    python verifier/verify_deletion_optima.py --case 12 3 --output certificate/case_12_3.json
    python verifier/export_search_certificates.py --case 12 3
    python verifier/check_search_certificate.py --case 12 3

Repeat with (12,4), (13,4), (14,5), and (15,5). To regenerate all ordinary
computation records, run the verifier without --case. The (12,3) search is
the slowest case on the recorded Windows machine.

All computations use exact integer bitsets. SHA-256 values are fingerprints
for the exact encodings documented above, not cryptographic assumptions in
the mathematical proof.
