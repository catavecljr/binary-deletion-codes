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

- [候选球与实际拒绝用例](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47085107937) 检查完整的小端记录、BD-04 全部真实输入及交换、重复、截断等变体，并试编译真实词/球的分块内核证明。
- [图与整树内核试验](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47086456951) 对提供的图表单独执行 48 字节内核计算，并核对实际图单元；该计算有 20 分钟限时。提供的行与真实删除球的逐窗口对应仍须完整认证。
- [分节点试验](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47086968414) 逐个验证子树和游标的组合，衡量单叶与根着色的内核开销。[数学归约作业](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47087227922) 核验已认证的行、度序及搜索前提如何导出无团结论。

先用 `gh run view <运行号> --json headSha,status,conclusion,jobs` 检查已有作业。每个托管附件含受检 head、命令及数字退出码；同一运行中可有已通过和仍待修正的不同组件。构建与重放均在 GitHub 托管 runner 完成。阶段版的五项 Lean 和论文归档属于 [PR #1](https://github.com/catavecljr/binary-deletion-codes/pull/1)。
