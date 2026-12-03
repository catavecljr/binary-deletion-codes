# Binary Deletion Codes 协作接续

2026-12-03 北京时间。本轮进度以 `research/progress` 为汇总入口，原始计算成果见 [v0.1.0 冻结版](https://github.com/catavecljr/binary-deletion-codes/releases/tag/v0.1.0)。

| 命题 | 已有证据 | 接续工作 |
| --- | --- | --- |
| BD-01 · M₃(12) = 12 | GitHub 完整内核作业及最终公理审计通过。 | 将通过记录与发布提交对照。[CI 记录](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47023554284) |
| BD-02 · M₄(12) = 6 | 无条件定理和公理输出已归档。 | 纳入发布提交的干净复验。[审计](BD-02/axioms.log) |
| BD-03 · M₄(13) = 7 | 协作者独立重放 9,548 个 Python 节点。Linux 的最终 Lean 构建及四项公理审计通过，已核对原始作业附件。 | 在同一发布候选上归档类型和数字退出码。[BD-03 证据](BD-03/README.md) |
| BD-04 · M₅(14) = 6 | Windows 和独立 Linux 运行均构建了 64 个权重分片，类型与公理审计通过。两次独立 Python 回放均检查了 48 个节点。 | 归档到同一发布候选。[独立 Linux 证据](BD-04/DELIVERY.md) |
| BD-05 · M₅(15) = 7 | 本机 Lean 4.36.0 重放 159 个搜索分片，最终定理及公理审计通过。Python 独立重放 2,668 个节点。 | 在干净检出独立复核新的颜色覆盖证书、根分支和最终定理。[本轮审计](BD-05/axioms.log) |

`StellarMind-sci` 的记录涵盖冻结版 173 项文件哈希、九项 Lean 依赖、Python 单元测试及 BD-03、BD-04 的独立证书与 Linux 审计。此次合入的证据来自 [`ec8024f`](https://github.com/catavecljr/binary-deletion-codes/commit/ec8024fb37712cc1ec36ea64b3e0dfeb4dfe3fcc) 及其前序证据提交。[协作 PR](https://github.com/catavecljr/binary-deletion-codes/pull/1)

## 仍待完成

- 候选 `12650d7` 修复了初稿的 PDF 指纹列重叠。BD-02/04、五棵 Python 冻结树、五个测试、173 项文件哈希以及论文 PDF 均已通过；其余 Lean 回执和归档见[当前运行](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47078529747)及[班次交接](../HANDOFF_20261203_1515.md)
- 另开冻结字节重放 PR。先交付 BD-04 的绑定与健全性样板，逐组完成后在最终发布候选验收。阶段版和 `v1.0.0` 按[发布验收口径](RELEASE-ACCEPTANCE.md)推进。
- 完成论文源稿、PDF、引用与复现说明的版本核对，保留已有文献覆盖边界。核对发布归档的文件清单和 SHA-256，把 CI、审计、论文和 `v1.0.0` 绑定到同一提交。

协作回报应包含实际基线 SHA、通过的步骤、失败日志以及仍需接手的工作。最终审计用三项标准公理核对，分别为 `propext`、`Classical.choice` 和 `Quot.sound`。
