# BD-04 · 冻结字节重放

复核输入来自冻结提交 `13f2aa36b5cafde4ed13be43c37e7df21061eb8e`。候选删除球文件共 604,032 字节，含 9,438 条严格递增的 64 字节小端记录。前序树共 48 字节，每个字节均为分支标签 1。其结构由当前状态的确定性着色与必需子分支决定。[输入比对原始日志](BD04-input.log) · [发布验收条款](../RELEASE-ACCEPTANCE.md)

本分支独立复核这份字节证书。验收结论为 `NoBallClique 14 5 5`；需由冻结输入的解码、候选完备性、图与顺序、搜索健全性、完整消费共同导出。截断、尾随、非法标签和缺支须有可重复的拒绝结果。权重证明和阶段版的回执归档在[阶段版索引](../BD-04/DELIVERY.md)。

## 已取得的证据

| 受检提交 | 检查结果 |
| --- | --- |
| `b61476b` | 托管 Lean 编译输入常量并把它们写回两个二进制文件；604,032 和 48 字节分别逐字节等于冻结 Git blob。[绑定回执](../../reports/frozen-bd04/47082366961/frozen-BD04-input-1/input-binding.log) |
| `052ff24` | 从原始输入解码 9,438 个球，与从所有码字重建的候选核对一致。Lean 运行时得到 `replay=some 48`，四种树损坏均被拒绝。[原始执行输出](../../reports/frozen-bd04/47083851509/frozen-BD04-replay-1/full-replay.log) |
| `052ff24` | 一般图上的 `replay_sound` 和 `replay_consumes` 通过 Lean 内核，八项例子符合预期。两定理的原始公理集合均为 `propext`、`Classical.choice`、`Quot.sound`。[类型与公理](../../reports/frozen-bd04/47083851509/frozen-BD04-tree-1/fixtures.log) |
| `ad03bcb` | 实际 48 字节再次返回 `some 48`。候选记录交换、重复或截断均被拒绝；树的错误根叶、非法标签、缺支、截断及尾随均返回 `none`。[逐项结果](../../reports/frozen-bd04/47085107937/frozen-BD04-replay-1/full-replay.log) |
| `ad03bcb` | 实际码字与候选行各取 16 个，两个样本分片的 Lean 命令均退出 0。[逐命令回执](../../reports/frozen-bd04/47085107937/frozen-BD04-calibration-1/commands.log) · [全部 404 个分片的独立作业](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47089250269) |

运行 `47086456951` 在 `7e2cc705` 上复验了真实树的截断、尾随、非法标签和必需子分支被错误剪枝，四项均返回 `none`。独立夹具直接删去必需子标签也被拒绝。真实树驱动及夹具各自退出 0。[变异、逐项原文与适用性比对](../../reports/frozen-bd04/rejection-acceptance.md)

## 实际输入上的无条件定理

受检提交 `91c88fba552ae7121fde5b394a99b3566918df62` 的联合验收已通过。Lean 从冻结字节导出 `BinaryDeletion.Frozen.BD04.noBallCliqueFromFrozenBytes : BinaryDeletion.NoBallClique 14 5 5`。原始 `#print axioms` 仅列出 `propext`、`Classical.choice`、`Quot.sound`。整树汇总、最终模块和公理核查均退出 0。[最终类型与原始公理](../../reports/frozen-bd04/47175183012/frozen-BD04-final-replay-1/final.log) · [实际命令与退出码](../../reports/frozen-bd04/47175183012/frozen-BD04-final-replay-1/commands.log) · [证据索引](../../reports/frozen-bd04/verified-components.md)

| 证明环节 | 托管结果 |
| --- | --- |
| 全图的边与置换 | `bc2f33b` 的 148 个实际分块及汇总均通过，核对全部 9,438 个顶点。Lean 给出 `frozenCells`、`frozenRanks`，两项只有三项标准公理。[原始类型与公理](../../reports/frozen-bd04/47097790762/frozen-BD04-graph-full-1/graph-shards/FrozenBD04FullGraph.log) · [逐模块耗时与退出码](../../reports/frozen-bd04/47097790762/frozen-BD04-graph-full-1/full-graph.log) |
| 原始排序与球解码 | `160b917` 上全部 9,437 个相邻比较、`frozenIndexOrder` 和无前提的 `decode_frozen_file` 均通过。真实小端字节解码为 `some boundRows`，最终公理为三项标准公理。[类型、原始公理及退出码](../../reports/frozen-bd04/47098902622/frozen-BD04-input-order-1/order-decode.log) |
| 冻结图的度数 | `921b881` 分级合成 `efebd1c` 的 295 个已验证分块。内核定理 `frozenDegrees` 覆盖全部 9,438 个顶点，最终模块退出 0，仅依赖 `propext`、`Classical.choice`、`Quot.sound`。[原始类型、公理和逐模块退出码](../../reports/frozen-bd04/47148950301/frozen-BD04-degrees-1/assemble.log) · [附件 15748122766 的校验回执](../../reports/frozen-bd04/47148950301/frozen-BD04-degrees-1/receipt.json) |
| 实际树上的内核消费 | `9779de33` 的独立整树作业和 `91c88fba` 的联合作业均给出 `NodeChunks.consumes : replayIndexed rowAtRank 9438 5 treeBytes.data = some 48`。Lean 导出的树与冻结 Git blob 逐字节相等，长度为 48。[独立整树](../../reports/frozen-bd04/47158177434/combined-tree.log) · [联合输入比对](../../reports/frozen-bd04/47175183012/frozen-BD04-final-replay-1/inputs.log) · [联合整树类型与公理](../../reports/frozen-bd04/47175183012/frozen-BD04-final-replay-1/FrozenNodeChunksBD04All.log) |

### 复用已通过的度数分片

单独复验汇总时，在触及本页或验证源码的提交上加 Git trailer `Frozen-BD04-Degree-Assembly: 47137281223`。该作业直接取 `efebd1c` 的图对象、校准块和八个分片，核对托管附件身份、依赖源码、工具链和各对象哈希，并从本次检出的冻结文件重建图源码和行字节，逐一比对。295 个块经 42 个中间模块汇入 `FrozenBD04Degrees`。结果见 `frozen-BD04-degrees-1/assemble.log` 中的类型、公理及退出码；`head.log` 记录汇总提交，`shared-candidate` 命令记录生产者提交。联合复验仍在其候选 SHA 上生成分片。[已通过的分片与附件身份](../../reports/frozen-bd04/47137281223/object-artifact-index.json)

## 同一提交的联合复验

度数和整树两项通过后，提交一项证据更新，触及本页等工作流监听路径，并加 Git trailer `Frozen-BD04-Final: verify`。可用 `gh run view <运行号> --json headSha,status,conclusion,jobs` 核实实际受检 SHA、运行的作业及退出状态。

联合运行先在同一 SHA 校准度数首块、验证八个分片。汇总作业在干净检出中校验同一次运行的输入、工具链、对象哈希和区间覆盖，再编译 `frozenDegrees`。随后这个 runner 逐字节绑定两个冻结文件，验证候选、顺序、全图及整树，检查 48 字节消费，编译最终定理并核对公理。归档附件 `frozen-BD04-degrees-1` 和 `frozen-BD04-final-replay-1`；后者的 `head.log`、`inputs.log`、`commands.log`、`final.log`、`final-axioms.log` 记录受检 SHA、冻结输入、逐命令退出码、类型与原始公理。重试时附件末尾数字取实际 run attempt。[实例源码](FrozenBD04ExactReplay.lean) · [联合复验命令](check_final_replay.sh)

本次联合验收由 `degrees / assemble` 作业执行。第 6 步汇总覆盖全部 9,438 行的 295 个度数块，第 8 步核对冻结输入并完成联合证明。常规 `check` 作业为 skipped。[托管执行步骤](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47175183012/job/144523806824) · [度数汇总原文](../../reports/frozen-bd04/47175183012/frozen-BD04-degrees-1/assemble.log)
