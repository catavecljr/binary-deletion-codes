# BD-02 冻结字节托管回执

GitHub Actions 托管运行 `47250054852`（attempt 1）的 12 个作业全部通过。2026-12-04 10:27:28（北京时间，UTC+8），最终作业在 `ubuntu-24.04` 上完成，给出 `maxCodeSize 12 4 = 6`。12 份回执的 `checkout` 和 `GITHUB_SHA` 均为 `be0c228d401782586a4a8e7d0cdd8599516af9e6`。[托管运行](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47250054852) · [最终作业](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47250054852/job/144767216109) · [原始身份记录](final/identity.log)

## 最终类型与公理

Lean 4.36.0 输出了以下两条闭合定理。联合证书 `BinaryDeletion.Frozen.BD02.frozenFileCertificate` 同时给出球文件解码、行序严格递增、75 字节完整消费和无 5 团结论。三条定理的原始公理输出均为 `[propext, Classical.choice, Quot.sound]`。[Lean 输出原件](final/final.log) · [审计脚本输出原件](final/final-audit.log)

```lean
BinaryDeletion.Frozen.BD02.noBallCliqueFromFrozenBytes : BinaryDeletion.NoBallClique 12 4 5
BinaryDeletion.Frozen.BD02.maxCodeSizeFromFrozenBytes : BinaryDeletion.maxCodeSize 12 4 = 6
```

最终回执中的 246 条命令逐条记录退出 0。其中包括 218 个度数汇总模块、全图与度数总定理的编译。输入、树和八个图作业交给最终作业的 10 个证明包，在生产端与消费端记录的 tar.gz SHA-256 逐个相同。[实际命令与退出码](final/commands.log) · [全图与顺序定理](final/FrozenBD02FullGraph.log) · [度数总定理](final/FrozenBD02Graph.log)

最后两条实际命令均退出 0。

```sh
timeout -k 15s 20m lean --threads=1 -s 65536 /home/runner/work/binary-deletion-codes/binary-deletion-codes/05-LEAN/Frozen/BD02/Final.lean
python -B /home/runner/work/binary-deletion-codes/binary-deletion-codes/05-LEAN/Frozen/BD02/audit.py /home/runner/work/_temp/receipts/final.log
```

## 原始附件

以下 12 份 ZIP 均已核对 GitHub 工件标示的 SHA-256、大小及 ZIP 完整性。最终工件 `15802540764` 原件为 44,295 字节，包含 249 个条目。上方可读日志直接取自该 ZIP。

| 作业 | 原始工件 | ZIP SHA-256 |
| --- | --- | --- |
| [basis](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47250054852/job/144763189541) | [bd02-receipts-basis-1.zip](bd02-receipts-basis-1.zip) · [GitHub 工件 15800035190](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47250054852/artifacts/15800035190) | `209e8a598f696d8e8fc63fc73d5eb37d7011660935755f902b0b8920ae5e66e7` |
| [input · success](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47250054852/job/144764018991) | [bd02-receipts-input-1.zip](bd02-receipts-input-1.zip) · [GitHub 工件 15799575385](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47250054852/artifacts/15799575385) | `18b32ea4aacbbf940453be9e80948fb889016e906a48e79c2f6f7742c5b751d5` |
| [graph-3 · success](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47250054852/job/144764018837) | [bd02-receipts-graph-3-1.zip](bd02-receipts-graph-3-1.zip) · [GitHub 工件 15799895660](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47250054852/artifacts/15799895660) | `478247afbbd847e618a717bd455814b43aaef4c3e5cab7c250f524890d6c40e4` |
| [graph-5 · success](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47250054852/job/144764018903) | [bd02-receipts-graph-5-1.zip](bd02-receipts-graph-5-1.zip) · [GitHub 工件 15801700112](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47250054852/artifacts/15801700112) | `e84a564886ca4591265bbaa9930ec0a8133cfdf5fac217e8cb9ff43c850f86b7` |
| [graph-6 · success](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47250054852/job/144764018885) | [bd02-receipts-graph-6-1.zip](bd02-receipts-graph-6-1.zip) · [GitHub 工件 15799975625](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47250054852/artifacts/15799975625) | `fd3cf905358c74fdccf7baf14c6b3a4837f05d313ad2a2b8b00880cc7ea1f2dd` |
| [graph-7 · success](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47250054852/job/144764018825) | [bd02-receipts-graph-7-1.zip](bd02-receipts-graph-7-1.zip) · [GitHub 工件 15802040005](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47250054852/artifacts/15802040005) | `cc4073b93ead2003c6277fcdef0f980f54c75c536ad6c2e1ad1e94a2b6ca0b0c` |
| [graph-0 · success](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47250054852/job/144764018876) | [bd02-receipts-graph-0-1.zip](bd02-receipts-graph-0-1.zip) · [GitHub 工件 15802380154](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47250054852/artifacts/15802380154) | `62056151ccfcc0cbdd95de983b2dc1a6dd21b6327a3dffe7e3b43ae96709e172` |
| [graph-1 · success](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47250054852/job/144764018892) | [bd02-receipts-graph-1-1.zip](bd02-receipts-graph-1-1.zip) · [GitHub 工件 15802460036](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47250054852/artifacts/15802460036) | `09a6a1ba6889c31fd60037cb0c6e5157ac4d8f75004731ab8a383155754af4d0` |
| [graph-4 · success](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47250054852/job/144764018840) | [bd02-receipts-graph-4-1.zip](bd02-receipts-graph-4-1.zip) · [GitHub 工件 15802730012](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47250054852/artifacts/15802730012) | `08029b75fcd66c37b534ac17eb5145bf759c45b609bea63a92cdca83d85fd6cf` |
| [graph-2 · success](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47250054852/job/144764018952) | [bd02-receipts-graph-2-1.zip](bd02-receipts-graph-2-1.zip) · [GitHub 工件 15803240034](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47250054852/artifacts/15803240034) | `f0ae12181f0e25f722a13a6b175654dda52bf912703c7d9685882f1d033b4875` |
| [tree · success](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47250054852/job/144764018933) | [bd02-receipts-tree-1.zip](bd02-receipts-tree-1.zip) · [GitHub 工件 15802830498](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47250054852/artifacts/15802830498) | `d42a2076aa3dab3731f709a4b21d4d1288bd5cb8bbe83e845f9b5b3736cd4ff4` |
| [final · success](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47250054852/job/144767216109) | [bd02-receipts-final-1.zip](bd02-receipts-final-1.zip) · [GitHub 工件 15802540764](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47250054852/artifacts/15802540764) | `ee03816045ad4069ff0594f39920e2183d36597c50effa0bba1b3db6e941bdfa` |

## 各阶段结果

基础回执的 `identity.log` 记录检出 SHA。`commands.log` 记录基础 Lean 构建、通用重放测试、输入绑定和图输入模块编译均退出 0。`inputs.log` 记录 Lean 导出的 80,256 字节候选球和 75 字节树逐字节等于冻结 Git blob。`fixture.log` 保留通用重放健全性的类型、公理以及正负样例的实际输出。

候选覆盖作业在同一 SHA 上编译了 4,096 个码字和 2,508 行候选的双向成员资格、严格行序及冻结文件解码定理。三项原始公理输出均为 `[propext, Classical.choice, Quot.sound]`。实际球流正控通过，截断、交换前两行和重复末行均遭拒绝，见 ZIP 内的 `input/reject-ball.log`。

八个图分片的 `commands.log` 与 `objects.txt` 共记录 40 个邻接块、1,524 个度数块，每个模块仅出现一次，编译均退出 0。基础工件的 `graph-generate.log` 记录 2,508 个顶点及 206,666 条边。分片的联合定理已在最终作业中编译。

树作业的 850 个模块均退出 0。见 `tree/FrozenNodeChunksBD02All.log` 的 `replayIndexed rowAtRank 2508 5 treeBytes.data = some 75`，公理为 `[propext, Classical.choice, Quot.sound]`。原树的 75 个节点完整消费，截断、尾随字节、非法根标签、伪造根叶和伪造子叶均返回 `none`，原始输出见 `tree-rejection.log`。
