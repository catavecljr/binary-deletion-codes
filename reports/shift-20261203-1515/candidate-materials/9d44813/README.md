# Candidate paper and Python verification at 9d44813

The [Ubuntu job](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47084728435/job/144177612515) succeeded at `9d44813b46f8a043afc9858f045692a8ceb630f4` on 3 December 2026, 18:18:33–18:23:24 Beijing time. Its [input source](https://github.com/catavecljr/binary-deletion-codes/blob/9d44813b46f8a043afc9858f045692a8ceb630f4/paper/manuscript.md) has SHA-256 `98efed2cef18ebde4e84ccce96d89ea1d6092cea8ef3a2dd6442de7a2b3c7e2b`. Its [six-page PDF](manuscript.pdf) is 226,569 bytes and has [SHA-256](paper.sha256) `994cede3563e6d3a0575b6a0603113b55015b74f1611fb5ce41bbeb79e248e81`.

| Stage | Exit | Evidence |
|---|---:|---|
| Frozen inputs | 0 | Candidate certificate and witness inputs matched the frozen commit. The isolated freeze export matched [all 173 manifest entries](freeze-verify.stdout). |
| Python unit tests | 0 | [5 tests passed](pytest.stdout). |
| Independent frozen-byte replay | 0 | [All five trees passed](replay.stdout). The checked node counts in BD order were 1,990,243, 75, 9,548, 48 and 2,668. |
| Manuscript | 0 | [All five data and witness comparisons passed](manuscript-check.stdout). |
| Rendered PDF | 0 | [The PDF text audit](pdf-check.stdout) passed all ten graph and tree digests, all five appendix groups, and the case-to-proof method checks. |

The corrected proof attribution is visible on page 5, §9.1. BD-02 and BD-04 use integer weights on deletion outputs. BD-03 and BD-05 use branching and colouring in the residual graph. A separate PyMuPDF extraction reproduced both [sentences in the PDF](pdf-proof-methods.txt). This revision supersedes the proof description in the [12650d7 manuscript](../12650d7/README.md). Visual inspection of all six pages and a second text extraction confirmed that the ten digests fit the page 4 text area and all 38 words appear in the appendix on page 6.

The [original commands and exit codes](commands.log) identify each check. The [complete runner artifact](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47084728435/artifacts/15709340065) has GitHub artifact digest `dcdbf207597d1049ce13eaaa4f2c5f5df53ff6596502d1805435aa916af3a6e6`. All its files matched the runner's [SHA-256 manifest](artifact.SHA256SUMS) after download. This directory retains the PDF and selected raw receipts. The combined archive with five Lean audits has a separate job and digest.
