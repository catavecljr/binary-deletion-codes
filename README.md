# Five Exact Optima for Short Binary Deletion-Correcting Codes

[Download v1.0.0](https://github.com/catavecljr/binary-deletion-codes/releases/tag/v1.0.0) for the verified source, manuscript PDF, proof receipts and checksums. Each instance includes an explicit codebook and a replayable upper-bound certificate. The initial public computation snapshot is tagged `v0.1.0`. See [delivery status](DELIVERY-STATUS.md) for verification evidence.

| Instance | Word length | Deletions | Exact size | Excluded residual clique |
|---|---:|---:|---:|---:|
| BD-01 | 12 | 3 | 12 | 11 |
| BD-02 | 12 | 4 | 6 | 5 |
| BD-03 | 13 | 4 | 7 | 6 |
| BD-04 | 14 | 5 | 6 | 5 |
| BD-05 | 15 | 5 | 7 | 6 |

A code corrects up to *t* arbitrary deletions when every possible received subsequence determines at most one transmitted word. For words of a fixed length *n*, this is equivalent to requiring disjoint sets of length *n − t* subsequences. Under this definition, the five optima above have independently replayed finite computation certificates. For each instance, v1.0.0 includes a Lean proof of complete consumption of the original frozen proof tree, a no-clique theorem and an unconditional optimum theorem. The [Lean evidence summary](05-LEAN/LEAN-STATUS.md) links the type and axiom audits, and [delivery status](DELIVERY-STATUS.md) links the independent Python and Windows verification receipts.

## Reproduce the certificates

Use Python 3.12 or later from the repository root. The verifier uses only the standard library.

```sh
python -B 03-VERIFIER/independent/audit.py
python -B 03-VERIFIER/independent/audit.py --case 12 3
```

To verify the 173-file manifest, use a clean checkout of the initial computation snapshot:

```sh
git worktree add --detach ../binary-deletion-codes-v0.1.0 v0.1.0
python -B ../binary-deletion-codes-v0.1.0/00-FREEZE/verify_sha256.py
```

The independent checker verifies the codebooks, reconstructs the entire reduced graph for each case and replays the archived proof tree to rule out the target clique. The original recurrence-based verifier is also available.

```sh
python -B 06-ARCHIVE/xuan/outputs/open-problem-notes/verify_deletion_optima.py
```

- [Definition and the five instances](01-THEOREMS/FIVE-EXACT-OPTIMA.md)
- [Exact codewords](02-CONSTRUCTIONS/CODEWORDS.json)
- [Mathematical reduction and algorithm audit](03-VERIFIER/ALGORITHM-AUDIT.md)
- [Binary certificates and format](03-VERIFIER/original/DC/certificate/README.md)
- [Replay logs](03-VERIFIER/verification-logs)
- [Literature and priority assessment](04-LITERATURE/LITERATURE-REVIEW.md)
- [Lean source and status](05-LEAN/LEAN-STATUS.md)

## Prior work

The initial literature review confirms published intervals for all five parameter pairs. It has open coverage gaps, including early tables and a thesis. The public release makes no priority claim. [Literature assessment](04-LITERATURE/NOVELTY-ASSESSMENT.md)

## Release scope

This snapshot is derived from the December 3, 2026 research freeze. It contains the research evidence, project source, pinned dependency metadata and logs with local paths removed. The Lean installer, expanded dependencies and machine-specific archival records are kept in the original local freeze. [Publication record](PUBLICATION.md)

## License and citation

See the [license scope](LICENSE) for code and generated certificate data, and [CITATION.cff](CITATION.cff) for the project citation. The reproduction bundle is archived on Zenodo at [`10.5281/zenodo.24794763`](https://doi.org/10.5281/zenodo.24794763).
