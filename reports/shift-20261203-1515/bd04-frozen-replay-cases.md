# BD-04 frozen-byte replay cases

The input pair at `v0.1.0` contains 604,032 candidate-ball bytes and 48 tree bytes. The tree excludes a clique of size five on 9,438 vertices. Its 48 nodes all have tag `0x01`. All five frozen instances use only tag `0x01`, so an explicit fixture is needed for successful cardinality pruning with tag `0x00`.

The checks below were run with the existing [Python tree checker](../../03-VERIFIER/original/DC/verifier/check_search_certificate.py) against the [independently rebuilt graph](../../03-VERIFIER/independent/audit.py). Use the same cases when validating the Lean checker. An adjacency row is a bit mask with vertex 0 at the lowest bit. For mutations, call the semantic checker on the mutated data so that the external hash comparison does not decide the result by itself.

| Input | Expected checker result |
| --- | --- |
| Unmodified BD-04 pair | Accept. Consume all 604,032 ball bytes and all 48 tree bytes. |
| Append `0x01` to the BD-04 tree | Reject. The root completes with one byte left. |
| Remove the last byte from the BD-04 tree | Reject. Input ends while a required child remains. |
| Replace the first tree byte with `0x02` | Reject the illegal tag. |
| Replace the first tree byte with `0x00` | Reject the cardinality claim at the root. |
| Remove the last ball byte | Reject the incomplete 64-byte record. |
| Swap the first two ball records, or append a duplicate final record | Reject the noncanonical candidate sequence. |
| Rows `[0]`, target 2, tree `[0x00]` | Accept one cardinality leaf. |
| Rows `[0]`, target 2, tree `[0x01]` | Reject the branch tag in a cardinality leaf. |
| Rows `[0, 0]`, target 2, tree `[0x01]` | Accept one branch node with an immediate proper-colouring cutoff. |
| Rows `[2, 1]`, target 2, tree `[0x01]` | Reject. The edge requires a child and there is no valid root colour cutoff. |

If the implementation imports converted chunks, add a negative case that omits a required subtree from a chunk while retaining the original bytes. The kernel check must reject the mismatch between the chunk and the scheduled children.
