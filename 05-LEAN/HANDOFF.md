# Binary Deletion Codes 协作接续

2026-12-03 北京时间。本轮进度以 `research/progress` 为汇总入口，原始计算成果见 [v0.1.0 冻结版](https://github.com/catavecljr/binary-deletion-codes/releases/tag/v0.1.0)。

| 命题 | 已有证据 | 接续工作 |
| --- | --- | --- |
| BD-01 · M₃(12) = 12 | GitHub 完整内核作业及最终公理审计通过。 | 将通过记录与发布提交对照。[CI 记录](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47023554284) |
| BD-02 · M₄(12) = 6 | 无条件定理和公理输出已归档。 | 纳入发布提交的干净复验。[审计](BD-02/axioms.log) |
| BD-03 · M₄(13) = 7 | 协作者独立重放 9,548 个 Python 证书节点。最终 Lean 定理已在源码中。 | 沿用协作者的构建，在 PR #1 补齐最终定理类型、原始公理日志和退出码。[协作 PR](https://github.com/catavecljr/binary-deletion-codes/pull/1) |
| BD-04 · M₅(14) = 6 | 已有 Lean 公理审计，协作者另行重放了 48 个 Python 节点。 | 本轮进度写入 GitHub 后，重新构建 64 个权重分片并复核最终定理和 Python 记录。[历史审计](BD-04/axioms.log) |
| BD-05 · M₅(15) = 7 | 本机 Lean 4.36.0 重放 159 个搜索分片，最终定理及公理审计通过。Python 独立重放 2,668 个节点。 | 在干净检出独立复核新的颜色覆盖证书、根分支和最终定理。[本轮审计](BD-05/axioms.log) |

`StellarMind-sci` 的四个协作提交核对了冻结版 173 项文件哈希、九项 Lean 依赖版本、五项 Python 单元测试，以及 BD-03、BD-04 的独立证书。最新已读回的提交为 [`a933cf7`](https://github.com/catavecljr/binary-deletion-codes/commit/a933cf7302e87da94d71e474e0111cb905781e2d)。

## 仍待完成

- 将 BD-03 的最终类型输出和公理审计接入 PR #1。其余审计随所用提交保留，独立复核由干净检出补齐。
- 在统一的发布提交上跑完 Python 证书复验、五项 Lean 审计和 Linux CI。发布入口应覆盖五项定理，并保存版本、命令、退出码和审计产物。现有 BD-01 工作流可以用作复验依据。
- 在论文和复现说明中记录两条检查路径。冻结的五棵字节树由 Python 独立回放。Lean 检查结构化证书和最终定理。最初交接另列的五份冻结树的 Lean 字节解析与重放入口仍待补齐或由项目负责人确认验收口径。
- 完成论文源稿、PDF、引用与复现说明的版本核对，保留已有文献覆盖边界。核对发布归档的文件清单和 SHA-256，把 CI、审计、论文和 `v1.0.0` 绑定到同一提交。

协作回报应包含实际基线 SHA、通过的步骤、失败日志以及仍需接手的工作。最终审计用三项标准公理核对，分别为 `propext`、`Classical.choice` 和 `Quot.sound`。
