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

发布条款还要求在实际输入常量上取得无条件的 `NoBallClique 14 5 5`。运行时的 `some 48`、对任意图的健全性定理、给定前提的数学归约分别归档。仅当具体前提也获得内核证明后，才在此登记最终实例。

## 实际输入上的无条件定理

完整的两向候选覆盖已经通过，覆盖全部 16,384 个码字和 9,438 个候选。数学归约也已通过，图的边、度数、置换和树消费是这一定理的前提。全图的边与置换已有内核回执。[按受检提交核对的命令、类型、公理和退出码](../../reports/frozen-bd04/verified-components.md)

| 剩余证据 | 现有 GitHub 作业 |
| --- | --- |
| 全图的边与置换 | `bc2f33b` 的 148 个实际分块及汇总均通过，核对全部 9,438 个顶点。Lean 给出 `frozenCells`、`frozenRanks`，两项只有三项标准公理。[原始类型与公理](../../reports/frozen-bd04/47097790762/frozen-BD04-graph-full-1/graph-shards/FrozenBD04FullGraph.log) · [逐模块耗时与退出码](../../reports/frozen-bd04/47097790762/frozen-BD04-graph-full-1/full-graph.log) |
| 原始排序与球解码 | `160b917` 上全部 9,437 个相邻比较、`frozenIndexOrder` 和无前提的 `decode_frozen_file` 均通过。真实小端字节解码为 `some boundRows`，最终公理为三项标准公理。[类型、原始公理及退出码](../../reports/frozen-bd04/47098902622/frozen-BD04-input-order-1/order-decode.log) |
| 冻结图的度数 | `160b917` 的 runner 失联；没有可恢复的度数附件或 Lean 退出码。`61856c9` 用连续零段和一段还原实际邻接行并核对宽度和度数。先在第 0、4,719、9,437 行校准，通过后再验证 295 块、2,360 个窗口及覆盖定理。[失联注释与作业元数据](../../reports/frozen-bd04/47098902622/failed-144227223061/) · [度数作业](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47125087001) |
| 实际树上的内核消费 | `7bc661c` 已输出全部 47 个非根节点的成功退出码。随后 runner 收到关闭信号，步骤退出 143。`17d3039` 将尚缺的根着色优先，首个真实模块校验 128 个顶点，随后组合剩余分片及节点。旧作业未上传对象，新作业在同一 runner 重建合成所需的对象。[原始 runner 日志](../../reports/frozen-bd04/47098107926/failed-144224537779/runner.log) · [根分块作业](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47124474292/job/144317114047) |

四项具体回执均通过后，在同一协作分支上用一次带有 Git trailer `Frozen-BD04-Final: verify` 的证据更新提交启动联合复验。该提交需改动工作流监听的路径，如本页。已有运行可先用 `gh run view <运行号> --json headSha,status,conclusion,jobs` 核对。联合复验在同一干净 runner 上依次生成并验证各模块，图常量只生成一次，再编译下列入口并检查原始公理。正式回执为附件 `frozen-BD04-final-replay-1` 内的 `head.log`、`commands.log`、`final.log` 和 `final-axioms.log`。[实例源码](FrozenBD04ExactReplay.lean) · [联合复验命令](check_final_replay.sh)
