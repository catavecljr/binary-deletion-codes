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

## 接棒入口

| 托管作业 | 验收内容 |
| --- | --- |
| [完整候选覆盖](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47089250269) | 404 个分片分别核对 16,384 个码字和 9,438 个球见证，再组合为集合相等定理。 |
| [小端解码](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47088234853) · [原下标顺序](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47090791951) | 对冻结文件的每条记录核对 512 位宽度、实际解码等式与严格递增次序。 |
| [图与整树](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47086456951) · [逐节点验证](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47086968414) | 在提供的图行上直接核对 48 字节，整树内核求值限时 20 分钟；逐节点路径分别测量单叶与根着色。图单元还要与删除球不相交逐项对应。 |
| [按输出位列验证邻接表](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47091244114) | 用 64 个真实顶点、512 个输出位列和一行 9,438 位邻接数据校准优化方案。仅这 64 个顶点有该样本的列证明。 |
| [数学归约](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47089839094) | 由候选、边、排序、消费等前提推出无团。上一作业在重写后余下常量布尔式，修订入 `f33b86c`。同一旧版本的排队试验 `47087227922` 已撤回。[原始编译错误](../../reports/frozen-bd04/47085107937/frozen-BD04-bound-1/bridge.log) |

接棒先用 `gh run view <运行号> --json headSha,status,conclusion,jobs` 查看已有任务。完成后用 `gh run download <运行号> -n frozen-BD04-<组件>-1 -D <仓库外目录>` 取附件，按 `head.log`、`commands.log` 的数字退出码和原始输出逐项归档。遇到局部失败先定位对应组件。阶段版的五项 Lean 和论文归档在 [PR #1](https://github.com/catavecljr/binary-deletion-codes/pull/1)。
