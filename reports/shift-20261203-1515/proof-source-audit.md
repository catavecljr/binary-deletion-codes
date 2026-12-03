# BD-03、BD-04 证明源码与 BD-04 发布证据审查

审查日期为 2026-12-03，北京时间。源码基准为 `collab/shift-20261203-1515` 的 `ad94b708f2edc1a9724474ca6ee7cb71d9c9c9e4`。本项只读检查定理源码、项目内导入和已有日志。这里报告的 Lean 输出均来自标明的历史文件，本次静态审查没有启动 Lean 或 Lake。

## 项目内传递依赖

从两个最终公理审计入口开始，递归解析 `import` 和 `public import`，按模块名去重。遇到 `BinaryDeletionFormalization` 下的导入即定位到对应源码并继续，遇到 Lean 标准库或 Mathlib 则登记外部依赖。对每个到达的项目文件屏蔽行注释、嵌套块注释和字符串，再按完整标识符匹配五个词，同时保留原文对照计数。入口文件本身计入模块数。`#print axioms` 是查询指令。

| 最终审计入口 | 本地模块 | 本地生成模块 | 未解析的项目导入 | 源码中 `sorry / admit / axiom / native_decide / sorryAx` |
| --- | ---: | ---: | ---: | --- |
| BD03FinalAxiomAudit | 244 | 209 | 0 | 0 / 0 / 0 / 0 / 0 |
| BD04FinalAxiomAudit | 85 | 64 | 0 | 0 / 0 / 0 / 0 / 0 |

两个闭包共用 17 个项目模块。原文与屏蔽后的匹配计数一致，注释和字符串也没有这五个完整词。BD-03 的外部直接导入有 1 个 `Init` 模块和 7 个 Mathlib 模块，BD-04 有 1 个 `Init` 模块和 8 个 Mathlib 模块。第三方库内部声明不计入项目源码计数。静态计数说明源码覆盖范围，实际定理使用的公理以对已编译定理的查询输出为准。

可复核模块集合的 SHA-256 取模块名按 Unicode 升序排列、UTF-8 编码，每行一个模块名，含末尾 LF。BD-03 为 `15e56562d14a31ef6f6d3c86a826bc2b20d9055af8771d53b00f55960dbb861f`，BD-04 为 `bdacdfc75f9fc6fc0479149c86538b354c0a6d0664f53a57bd288d50134f4e68`。该指纹标识模块名集合，文件内容由上述提交定位。[BD-03 审计入口](../../05-LEAN/source/Lean-Formalization/BD03FinalAxiomAudit.lean) · [BD-04 审计入口](../../05-LEAN/source/Lean-Formalization/BD04FinalAxiomAudit.lean)

## BD-03 的证明路径

最终声明 `BinaryDeletion.BD03.maxCodeSize_13_4` 以无前提等式表达长度 13、纠正任意四次删除的码最多含 7 个码字。下界对七个码字检查删除球及互异性。上界从 `modelValid` 和 `packingBound` 得到剩余图无 6 阶团，再用 `code_card_le_of_noBallClique` 回到原码的大小。209 个生成模块分为 32 个输入路由块、16 个归属表分块、4 个归属范围检查块和 157 个搜索模块。缩减模型及搜索也依赖共享的 BD-01 基础模块，目录名不能用来截断这一依赖。[精确值声明](../../05-LEAN/source/Lean-Formalization/BinaryDeletionFormalization/BD03Exact.lean) · [模型有效性](../../05-LEAN/source/Lean-Formalization/BinaryDeletionFormalization/BD03Validity.lean) · [搜索上界](../../05-LEAN/source/Lean-Formalization/BinaryDeletionFormalization/BD03Search.lean)

BD-03 仓库已包含最终定理与四项公理查询的源码。`05-LEAN/BD-03` 中只收录了冻结时的 README，此提交的进展表将生成证明块标为回放中。本审查在上述提交中未找到 BD-03 最终入口通过的输出。应把“定理及各导入文件齐备”与“最终内核回放通过”分别记录。[进展表](../../05-LEAN/PROGRESS.md) · [BD-03 冻结记录](../../05-LEAN/BD-03/README.md)

## BD-04 的证明与已有证据

最终声明 `BinaryDeletion.BD04.maxCodeSize_14_5` 以无前提等式表达长度 14、纠正任意五次删除的码最多含 6 个码字。下界检查六词构造。Lean 上界使用加权覆盖，源码中有 166 个不同的九位输出带正整数权重，合计 47,900。躲开两个常量输出的每个球至少获得 10,003 分，五个互不相交球将至少获得 50,015 分，因此最多有四个这样的球。再计入至多两个触及常量输出的球，总代码字数至多为六。64 个检查模块中可逐项找到 512 个互异的长度 32 扫描分段，其起点恰为 0、32、…、16,352，覆盖全部 16,384 个输入。[精确值与分段汇总](../../05-LEAN/source/Lean-Formalization/BinaryDeletionFormalization/BD04Exact.lean) · [权重源表](../../05-LEAN/source/Lean-Formalization/BinaryDeletionFormalization/BD04Weights.lean) · [覆盖引理](../../05-LEAN/source/Lean-Formalization/BinaryDeletionFormalization/OutputCover.lean)

| 证据 | 可核对的内容 |
| --- | --- |
| [BD-04 既有公理输出](../../05-LEAN/BD-04/axioms.log) | 历史提交 `015c9eacc5293f886a3c1ab3cddc641fcecd6d95` 收录。四行分别对应 `lowerBound`、`noClique`、`exactOptimum`、`maxCodeSize_14_5`，逐行只列 `propext`、`Classical.choice`、`Quot.sound`。此文件当前 SHA-256 为 `a08aa62e50aaffbea265c46f2fe600a3ddb4c44d227796d5515e57d9d2191214`。 |
| [Python 回放元数据](../../03-VERIFIER/verification-logs/tree-14-5.json) 与 [输出](../../03-VERIFIER/verification-logs/tree-14-5.stdout.txt) | 既有 Python 检查记录退出码 0、9,438 个不同剩余删除球及 48 个无团树节点。Python 的树证书与 Lean 的权重上界采用不同论证。 |
| [BD-04 复现说明](../../05-LEAN/BD-04/README.md) 与 [进展表](../../05-LEAN/PROGRESS.md) | 维护者记录该项构建和公理审计通过，给出构建目标及最终查询命令。公共 `05-LEAN/build-logs` 内的共享 Definitions 冻结探针记录退出码 1，执行目标及时间均不同。 |

## v0.5.0 交付差额

按仓库的单项交付说明，BD-04 已有数学命题、构造、Python 证书及历史回放、完整 Lean 源码、加权上界说明、最终公理输出及复现命令。就本次审查的提交，仍需将以下证据与发布状态分别核对。[单项交付清单](../../05-LEAN/NEXT-STEPS.md) · [版本记录](../../CHANGELOG.md)

1. BD-04 专项 `lake build BinaryDeletionFormalization.BD04Exact` 及 `lake env lean BD04FinalAxiomAudit.lean` 的同版本原始执行记录，含源码提交、工具链、依赖版本、时间、命令、完整输出和退出码。现存四行文本可核对结果，不能据它还原这些运行元数据。
2. 将上述记录、证书及其哈希连到 BD-04 单项交付报告。此提交的当前进展页记录证明已构建，变更日志仍把 `v0.5.0` 列为计划。两者回答的问题分别是证明进展和正式发布。
3. 本地标签清单仅列 `v0.1.0`，当前提交中唯一的工作流是 `bd01-kernel.yml`。本项静态审查没有查询实时 GitHub Release 状态，也没有创建标签、发布或提交更改。正式发布状态应以负责人核准的远端标签和 Release 为准。
