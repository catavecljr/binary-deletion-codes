# Archived candidate distribution at 12650d7

The Ubuntu [bundle job](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47078529747/job/144219745470) succeeded on the first attempt at 19:31:54 Beijing time on 3 December 2026. All six input jobs and the distribution identify candidate `12650d7c729e6e164ac32cf7dff0a2c94c4f7e50`. The [GitHub artifact](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47078529747/artifacts/15714345323) has ID `15714345323`.

| Object | Bytes | Verified SHA-256 |
|---|---:|---|
| GitHub artifact ZIP | 9,844,466 | `39ecf879bc36732c4e6b387a5adb19f5a6982b7105b98038b08ae14eeff02612` |
| Inner candidate tar.gz | 9,844,002 | `1f6905129e9e47f3d76e27bcc8794e2f81919639a773bf3bd1f11d5a8aea466f` |

The downloaded ZIP matched the GitHub API digest and contained exactly two members, the candidate tarball and its `SHA256SUMS`. The streamed tarball passed its embedded file manifest for all 1,113 payload files. The path set and Git blob content IDs of all 1,016 source files matched the candidate tree from `git ls-tree -rz`. The top-level candidate marker and the six evidence `head.txt` files all matched the same full commit ID.

A second comparison independently downloaded the five original Lean artifact ZIPs and the original materials ZIP. All six matched their GitHub digests and internal file manifests. Their complete 95 files matched the corresponding tar entries by path and SHA-256. All 64 locally retained raw receipt files also matched. The run record reports attempt 1, and the direct downloads agree with the archived receipt bytes. [Artifact IDs, digests and comparison counts](github.json) · [Commands, exits and raw verifier output](verify.log)

On the Windows verification host, the ZIPs, original command transcript and inner distribution are kept in the workspace sibling directory `验证归档/12650d7/`. The independent verification completed with exit 0 at about 21:02 Beijing time. The full verifier invocation from the Git checkout was:

~~~powershell
python -B '..\验证归档\12650d7\verify_downloads.py' '..\..\.tools\verify-downloaded-archive.py'
~~~

The download and cross-receipt script had SHA-256 `40d59a9dbfab6e2d2071911657dbdfa206c09f139bde3a9ca546b7b587775647` and the streaming tar/Git verifier had SHA-256 `69b70e482f8350b087b894e7e000ed7308a6b5687407620c4181dcbfa4893cf0`. The tracked transcript uses LF line endings. The raw host transcript is preserved beside the downloads.

This receipt applies to the 12650d7 manuscript. The case attribution in §9.1 was subsequently corrected in the [9d44813 paper and evidence](../../candidate-materials/9d44813/README.md).
