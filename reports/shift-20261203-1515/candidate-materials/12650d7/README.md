# Reviewed paper and frozen Python evidence at 12650d7

The [Ubuntu materials job](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47078529747/job/144156032158) succeeded at commit `12650d7c729e6e164ac32cf7dff0a2c94c4f7e50` on 3 December 2026, 17:42:05–17:46:00 Beijing time. The exact [manuscript source](https://github.com/catavecljr/binary-deletion-codes/blob/12650d7c729e6e164ac32cf7dff0a2c94c4f7e50/paper/manuscript.md) has SHA-256 `3e775bc2b18aa8488f1af0f0273b7b921732a19c60828d6a4e307e2741140069`.

| Check | Exit | Outcome |
|---|---:|---|
| Compared candidate and freeze inputs, then verified the original freeze export | 0 | [173 manifest entries matched](freeze-verify.stdout). |
| pytest | 0 | [5 passed in 0.06 seconds](pytest.stdout). |
| Independent Python byte-tree replay | 0 | [All five byte streams were consumed](replay.stdout). The BD-01 to BD-05 counts were 1,990,243, 75, 9,548, 48 and 2,668. |
| Compared the source and replay | 0 | [All five witnesses, optima, graph counts and graph/tree fingerprints matched](manuscript-check.stdout). |
| Rendered and inspected the paper on Ubuntu | 0 | [Pandoc and pdfLaTeX generated six pages](pdf-info.stdout). All ten complete digest strings and all five appendix witness groups matched the [PDF text check](pdf-check.stdout). |

The [reviewed PDF](manuscript.pdf) is 226,433 bytes. Its [SHA-256](paper.sha256) is `fa518f652afb5ba5965ffc8d8a4e1821d5ed55c295a20f8f5cd149097b4f8004`. Visual inspection of all six rendered pages confirmed the two aligned fingerprint blocks on page 4 and the five witness groups on page 6. An independent PDF reader located each 64-character digest exactly once within the page 4 text area and recovered all 38 words. This rendering supersedes [the earlier candidate](../732812b/README.md).

The [command log](commands.log) records the actual arguments, version probes and exits. The [full runner artifact](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47078529747/artifacts/15705950762) has GitHub artifact digest `a82cd72baa213c460883bb3d1c89e9c266a3d33b0ef0c617cf2608076f58fc97`. All files in that download matched the [original artifact manifest](artifact.SHA256SUMS). This directory retains the PDF and selected raw outputs. The full candidate archive that also binds five Lean audits is a separate, dependent workflow job.
