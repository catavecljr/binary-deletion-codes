# BD-02 冻结字节证明

本目录的验收目标是用长度 12、删除 4 位的原始候选球和搜索树证明剩余兼容图没有 5 团。把这个上界与两种常值输出的归约和已有的六个码字构造结合，即得 `maxCodeSize 12 4 = 6`。此前的精确值已有整数权重覆盖的独立证明，本目录为同一数值补充冻结树的证明路径。[六个码字的构造与权重证书](../../BD-02/README.md) · [冻结字节 PR #5](https://github.com/catavecljr/binary-deletion-codes/pull/5)

## 输入与固定版本

原件位于提交 `13f2aa36b5cafde4ed13be43c37e7df21061eb8e` 的 `03-VERIFIER/original/DC/certificate/`。输入步骤从 Git 对象库读取 blob，核对工作区字节、文件长度和 SHA-256，再从生成的 Lean 常量导出两个二进制文件，逐字节与原件比较。[原始证书目录](https://github.com/catavecljr/binary-deletion-codes/tree/13f2aa36b5cafde4ed13be43c37e7df21061eb8e/03-VERIFIER/original/DC/certificate)

| 文件 | 格式 | 字节数 | SHA-256 |
| --- | --- | ---: | --- |
| `balls_12_4.bin` | 2,508 个 32 字节小端位集，每一位对应一个 8 位输出 | 80,256 | `faa0130a7fd1ffaac267eeaaf0da6557b4b05ea414980ef6580a282fe5c79d7a` |
| `no_clique_tree_12_4.bin` | 前序编码，每节点一个标签 | 75 | `d67717c08947c9234faf18674a322d0ef4328bb90d6b2ef54933fd2cafb08d7c` |

## 从字节到上界

1. **候选球。** 解码定理把 `ballBytes` 还原为 `boundRows`，严格递增定理排除重复和乱序。覆盖证明检查全部 4,096 个码字，为避开两个常值输出的每个码字定位一行，再为每一行检查一项码字见证。由此得到成员资格的双向等价。[生成器](input_proof.py) · [行序](InputOrder.lean) · [解码](InputDecode.lean)
2. **兼容图与访问顺序。** 两个不同顶点相邻当且仅当它们的输出位集无交集。内核检查全部 2,508 × 2,508 个有序位置的邻接关系、每行的度数以及置换与逆置换。按度数降序访问顶点，度数相等时按冻结球行号升序访问。[图证书生成器](graph.py)
3. **树消费。** 生成器为根和各子节点提供着色层、剩余顶点、分支次序与消费位置。Lean 通过逐层、逐节点的等式检查这些中间值并拼接各子树。整树的验收等式为 `replayIndexed rowAtRank 2508 5 treeBytes.data = some 75`。[着色与分支见证](tree_generate.py) · [节点证明](tree_nodes.py)
4. **最终定理。** 一般健全性定理把完整消费与候选覆盖、邻接等式结合，推出 `NoBallClique 12 4 5`。最终审计目标位于命名空间 `BinaryDeletion.Frozen.BD02`，包括汇总输入、图与树事实的 `frozenFileCertificate`、上界 `noBallCliqueFromFrozenBytes` 和精确最优值 `maxCodeSizeFromFrozenBytes`。[一般上界](../../source/Lean-Formalization/BinaryDeletionFormalization/FrozenCliqueBound.lean) · [最终定理](Final.lean)

通用球解码、候选覆盖、图、着色与重放模块取自 PR #4 的 `cdae2534ed81e8ad32ef1535f2f1b91aeae8035f`。本分支把团上界证明参数化到 `n, t, k`。BD-02 的行表、图、树消费和最终定理需要本例各自的内核回执。[PR #4 源码](https://github.com/catavecljr/binary-deletion-codes/tree/cdae2534ed81e8ad32ef1535f2f1b91aeae8035f/05-LEAN)

## 如何核对托管回执

本目录的联合内核回执待归档。复核时从 PR #5 打开对应提交的 BD-02 Actions 运行，核对运行的完整 SHA 与作业是否实际执行。每阶段原始日志位于 `bd02-receipts-<stage>-<attempt>` 工件。[PR #5 检查](https://github.com/catavecljr/binary-deletion-codes/pull/5/checks) · [托管工作流](../../../.github/workflows/frozen-bd02.yml)

- 查看输入步骤的 Git blob 比较与 Lean 导出比对，再核对覆盖、图与树作业的实际命令、退出码和整树 `some 75`。
- 拒绝测试用原文件作正控。球流测试覆盖截断、交换前两行和重复末行。树测试覆盖截断、尾随、非法标签、错误根叶和错误子叶，另有小图检查缺少必需子分支。[球流拒绝用例](InputReject.lean) · [树拒绝用例](TreeReject.lean)
- 在 `final` 工件的 `commands.log` 查编译和公理审计的退出码，在 `final.log` 查相应定理的完整类型和原始 `#print axioms` 输出。联合验收要求同一受检提交的最终作业实际退出 0，列出的公理仅限 `propext`、`Classical.choice`、`Quot.sound`。[仓库验收条件](../../RELEASE-ACCEPTANCE.md)
