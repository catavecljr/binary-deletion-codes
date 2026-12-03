# Superseded manuscript rendering at 732812b

The Ubuntu materials job ran from 17:31:43 to 17:35:48 Beijing time on 3 December 2026 and succeeded at `732812b09f76a863953085f00a31fa0383edd52f`. The [workflow job](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47076898463/job/144150371611) and its [full artifact](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47076898463/artifacts/15703583913) identify the tested commit. GitHub reports SHA-256 `05a126f6ed04c6804b7df1c019b40ca8910674ebd1530329aca8616a717803e1` for the artifact archive.

| Check | Outcome |
|---|---|
| Frozen manifest and inputs | 173 payload files matched. The selected candidate inputs matched freeze commit `13f2aa36b5cafde4ed13be43c37e7df21061eb8e`. |
| Python unit tests | 5 passed, exit 0 |
| Independent Python byte-tree replay | All five accepted, exit 0. Node counts in BD order were 1,990,243, 75, 9,548, 48 and 2,668. |
| Manuscript comparison | Witness lists, data table, graph and tree digests agreed with the Python JSON for all five cases. |
| First PDF render | Pandoc and pdfLaTeX exited 0. Seven pages, 222,610 bytes. |

[Raw commands and exits](commands.log), [five-case JSON including the individual hashes](replay.stdout), [frozen-file check](freeze-verify.stdout), [pytest output](pytest.stdout), and [source comparison](manuscript-check.stdout) are archived here. The file `artifact.SHA256SUMS` is the runner's original manifest for the full downloaded artifact. All its listed files were checked after download. The [input manuscript](https://github.com/catavecljr/binary-deletion-codes/blob/732812b09f76a863953085f00a31fa0383edd52f/paper/manuscript.md) has SHA-256 `c268564fa23ccf453dcca26b46adf4cb77c2890b68c8f04b934d21db1f2d6355`.

Visual inspection of all seven pages found overlapping digest columns on page 4. The first CI text checks examined one witness and the proof-scope phrase, so both passed despite this defect. All 38 appendix words were recoverable from the PDF. The reviewed source revision uses fixed-width fingerprint rows and checks all ten complete digests and five appendix groups in the extracted PDF. The stricter digest check on this first rendering exits 1. This [superseded PDF](manuscript.pdf) and its [SHA-256](paper.sha256) preserve the evidence for this exact run.
