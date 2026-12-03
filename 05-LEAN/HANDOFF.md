# Binary Deletion Codes 协作接续

2026-12-03 北京时间。本轮进度以 `research/progress` 为汇总入口，原始计算成果见 [v0.1.0 冻结版](https://github.com/catavecljr/binary-deletion-codes/releases/tag/v0.1.0)。

| 命题 | 已有证据 | 接续工作 |
| --- | --- | --- |
| BD-01 · M₃(12) = 12 | GitHub 完整内核作业及最终公理审计通过。 | 将通过记录与发布提交对照。[CI 记录](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47023554284) |
| BD-02 · M₄(12) = 6 | 无条件定理在候选 `12650d7` 的 Linux 构建、类型探针及公理审计均通过。 | 纳入最终发布候选。[候选回执](../reports/shift-20261203-1515/candidate-lean/12650d7/BD02) |
| BD-03 · M₄(13) = 7 | 独立重放 9,548 个 Python 节点。已核对候选 `12650d7` 的最终 Lean 类型、四项公理审计和三个数字退出码。 | 纳入最终发布候选。[BD-03 证据](BD-03/README.md) |
| BD-04 · M₅(14) = 6 | 候选 `12650d7` 的 Linux 类型和公理审计通过。合并后从 `53e6421` 的空项目缓存重建 84 个模块，含全部 64 个权重分片，另用 Python 重放 48 个节点。 | 将相应阶段回执纳入最终发布候选。[核验证据](BD-04/DELIVERY.md) |
| BD-05 · M₅(15) = 7 | 候选 `12650d7` 的 Linux 作业通过。独立核对 159 组、1,268 个根分支和五组根着色，以及最终类型和公理。Python 独立重放 2,668 个节点。 | 纳入最终发布候选。[Linux 回执](BD-05/DELIVERY.md) |

`StellarMind-sci` 的记录涵盖冻结版 173 项文件哈希、九项 Lean 依赖、Python 单元测试及 BD-03、BD-04 的独立证书与 Linux 审计。已合入 [`ec8024f`](https://github.com/catavecljr/binary-deletion-codes/commit/ec8024fb37712cc1ec36ea64b3e0dfeb4dfe3fcc) 及其前序证据提交，以及 `12650d7` 上的 BD-02、BD-04 回执。协作者已确认阶段版和正式版的冻结字节验收口径。[协作 PR](https://github.com/catavecljr/binary-deletion-codes/pull/1) · [协作者确认](https://github.com/catavecljr/binary-deletion-codes/issues/2#issuecomment-7374425159)

## 仍待完成

- 汇总论文更正后的候选 `9d44813b46f8a043afc9858f045692a8ceb630f4`。其 BD-02、BD-04、五棵 Python 树和论文回执均已取得。BD-01 的 20 个分片、独立 BD-03/05 作业及最终归档可由同一运行接续。保留 `12650d7` 的独立运行和已归档证据。[修订候选 Linux 运行](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47084728435) · [阶段候选 Linux 运行](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47078529747)
- 冻结字节重放已在 [PR #4](https://github.com/catavecljr/binary-deletion-codes/pull/4) 开始。先交付 BD-04 的绑定与健全性样板，逐组完成后在最终发布候选验收。阶段版和 `v1.0.0` 按[发布验收口径](RELEASE-ACCEPTANCE.md)推进。五份真实树全部只使用标签 `1`，用独立样例覆盖合法标签 `0`。[样板验收用例](../reports/shift-20261203-1515/bd04-frozen-replay-cases.md)
- 已更正论文 §9.1。BD-02、BD-04 使用整数权重上界，BD-03、BD-05 使用分支与着色。已从修订后的六页 PDF 核对这段文字、十个哈希和 38 个码字。2007 年和 2016 年的上下界经原文核实，2015 年学位论文仍待取得。归档作业通过后，校对归档 SHA-256、内部文件清单和受检源码。[修订论文及回执](../reports/shift-20261203-1515/candidate-materials/9d44813/) · [文献复核](../reports/shift-20261203-1515/literature-review.md)

协作回报应包含实际基线 SHA、通过的步骤、失败日志以及仍需接手的工作。最终审计用三项标准公理核对，分别为 `propext`、`Classical.choice` 和 `Quot.sound`。
