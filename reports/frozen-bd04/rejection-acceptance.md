# BD-04 rejection cases

Run `47086456951` checked commit `7e2cc70593ef42ae965bd8040e273b34bea34c2c` on hosted Linux with Lean 4.36.0. The replay job compared both inputs with the frozen Git blobs at `13f2aa36b5cafde4ed13be43c37e7df21061eb8e`, decoded 9,438 masks from 604,032 bytes and reconstructed the same candidate sequence. Each mutation below was supplied directly to the semantic checker on the resulting graph with target 5. [Input binding](47086456951/frozen-BD04-replay-1/input-binding.log) · [Replay driver](../../05-LEAN/source/Lean-Formalization/FrozenBD04Run.lean) · [Raw replay output](47086456951/frozen-BD04-replay-1/full-replay.log)

| Frozen tree or change (zero-based offsets) | Input length | Raw replay result |
| --- | ---: | --- |
| Original tree | 48 | `vertices=9438 target=5 input_bytes=48 replay=some 48` |
| Remove the final byte with `tree.pop` | 47 | `truncated: none` |
| Append `0x01` | 49 | `trailing: none` |
| Replace byte 0 with `0x02` | 48 | `illegal root tag: none` |
| Replace the required branch at byte 1 with a premature `0x00` leaf | 48 | `missing required child: none` |
| Replace byte 0 with a premature `0x00` leaf | 48 | `false root leaf: none` |

The separate kernel fixtures check literal child omission. The complete `[1,1,1]` tree returns `some 3`. Removing its last required child gives `("missing child", none)`. On the two-vertex edge, a root branch without a child gives `("missing child on an edge", none)`. A valid `0x00` cardinality leaf returns `some 1`. [Fixture source](../../05-LEAN/source/Lean-Formalization/FrozenTreeTests.lean) · [Raw fixture output](47086456951/frozen-BD04-tree-1/fixtures.log)

| Hosted job | Executed command and status | Original ZIP and verified SHA-256 |
| --- | --- | --- |
| [check (replay), 144183723522](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47086456951/job/144183723522) | `lean --run FrozenBD04Run.lean`, exit 0. The log records the full `env LEAN_PATH=…` prefix, binding, build and numeric exits. [Commands](47086456951/frozen-BD04-replay-1/commands.log) | [15709873766](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47086456951/artifacts/15709873766) · `e828d686f8d68eb6ebb13fd9a7d7bb809b714a5006665d53550ea978271fa8f7` |
| [check (tree), 144183724345](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47086456951/job/144183724345) | `lake env lean FrozenTreeTests.lean`, exit 0. [Commands](47086456951/frozen-BD04-tree-1/commands.log) | [15711385897](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47086456951/artifacts/15711385897) · `5b4163802e82540774386fcbe613c25fa19d7a9359766ff0276c4127740f994d` |

Both downloaded ZIP digests matched their Actions artifact metadata. Each of the six replay logs and five fixture logs matched its archived Git blob byte for byte. [Replay receipt](47086456951/frozen-BD04-replay-1/receipt.json) · [Fixture receipt](47086456951/frozen-BD04-tree-1/receipt.json)

## Applicability to the joint proof commit

The following check compares all 30 paths, including the two test drivers, their local Lean imports, input binder, dependency pins (including the two upstream configuration files installed by the hosted job) and the frozen data with its checksum manifest. It returned exit 0 with no differences between the rejection job and the joint proof commit. Run it from the repository root in Bash. Set `candidate` to the merge candidate to repeat the comparison there.

```bash
checked=7e2cc70593ef42ae965bd8040e273b34bea34c2c
candidate=91c88fba552ae7121fde5b394a99b3566918df62
project=05-LEAN/source/Lean-Formalization
modules=(BD01Data BD01Model BallDP BallTable BitMasks CliqueSearch CliqueSplit
         Definitions EdgeTable FrozenBalls FrozenGraph FrozenTree NatTable
         OwnerTable PackedBallTable RankTable Reduction ResidualModel WordTable)
paths=(00-FREEZE/SHA256SUMS.txt 05-LEAN/Frozen/bind_bd04.py
       03-VERIFIER/original/DC/certificate/{balls_14_5,no_clique_tree_14_5}.bin
       "$project"/{FrozenBD04Run.lean,FrozenTreeTests.lean,lean-toolchain,lakefile.lean,lake-manifest.json}
       "$project"/.bootstrap/upstream-config/{root-git-manifest.json,root-lakefile.lean})
for module in "${modules[@]}"; do
  paths+=("$project/BinaryDeletionFormalization/$module.lean")
done
git diff --exit-code "$checked" "$candidate" -- "${paths[@]}"
```
