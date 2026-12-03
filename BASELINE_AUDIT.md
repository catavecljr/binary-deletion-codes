# 2026-12-03 15:15 班次基线审计

本次核对始于 14:45（日本时间）。研究基线为 `f5fb7fa6c887f5251e475c5cf1e97917db64cbb8`。完整的本机命令、退出码、两份清单的 SHA-256 及 GitHub 查询见[原始输出](reports/shift-20261203-1515/P0.log)。

## 版本和协作状态

| 远端引用 | 提交 | 作用 |
|---|---|---|
| `main`、`v0.1.0^{}` | `13f2aa36` | 公开计算冻结版。标注标签对象为 `49a89b72`，Release 于 2026-12-03 01:26:52 UTC 发布。 |
| `research/BD-01` | `a8583d35` | BD-01 内核验证工作流对应的提交。 |
| `research/progress` | `f5fb7fa6` | 包含上一行提交。其后依次有 BD-02、BD-04、阶段报告、BD-03 和 BD-05。 |
| 本地 `collab/shift-20261203-1515` | 从 `f5fb7fa6` 创建 | 本班独立分支。 |

当时的远端只有上述三个分支，一个标签和一个 Release；未见名为 `v0.1.0-freeze` 的标签。Issues 与 PR 的所有状态查询均为 0。GitHub 列出 `catavecljr` 为 admin、`StellarMind-sci` 为 write，本机 gh 活动账号为后者。冻结提交经 `git archive` 解到临时目录，运行该版本的 `00-FREEZE/verify_sha256.py`，得到 `PASS 173 payload files, SHA-256`。`git diff --exit-code` 确认研究基线与冻结版的 `00-FREEZE/` 和 `03-VERIFIER/` 完全相同。整棵树从冻结版到研究基线有 793 个文件变化。

## 交接稿的目录映射

提供交接稿的材料目录只有 PDF 和 `writing-block.md`。本次在其下的 `binary-deletion-codes/` 建立正式仓库检出。下列路径均相对检出根目录。

| 交接稿内容 | 实际位置 |
|---|---|
| 原稿、早期论文与报告 | `03-VERIFIER/original/DC/{source,paper,reports}/` |
| 历史 Python 验证器、单元测试、清单、二进制树 | `03-VERIFIER/original/DC/{verifier,certificate}/` |
| 新的独立检查器及重放日志 | `03-VERIFIER/independent/`、`03-VERIFIER/verification-logs/` |
| 早期 `Core.lean`、公理审计入口 | `03-VERIFIER/original/DC/lean/`，供核对历史源码 |
| 当前 Lake 工程 | `05-LEAN/source/Lean-Formalization/`，含活动证明模块及 BD-03/05 两份最终审计入口 |
| 分片及实例状态 | `05-LEAN/Residual/`、`05-LEAN/BD-01/` 至 `BD-05/`、主工程的 `BinaryDeletionFormalization/BD03Proofs/` 与 `BD05Proofs/` |

实际检出没有总纲列举的 `reproduce_all.ps1`。根目录重定位仅解决历史档案路径，当前定理、独立验证器及日志各有单独入口。

## 证明证据

| 实例 | 在基线审计中观察到的证据 |
|---|---|
| BD-01 | [公开最终 CI 作业](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47023554284/job/144036604040) 已成功。最终 `maxCodeSize_12_3` 的公理输出仅含 `propext`、`Classical.choice`、`Quot.sound`。 |
| BD-02、BD-04 | `05-LEAN/BD-02/axioms.log` 和 `05-LEAN/BD-04/axioms.log` 归档了两条最终定理的同类输出。 |
| BD-03、BD-05 | `68c47d38`、`f5fb7fa6` 各含无条件最终等式源码，分别有 209 和 423 个证明分片文件。两份 `BDxxFinalAxiomAudit.lean` 直接导入各自的 `BDxxExact`。两个实例均未查到对应最终日志或成功的公开 CI。 |

以上为上游证据核对，本次 P0 没有执行这五项的 Lean 编译。冻结版、活动分支的源码，以及通过内核检查的最终等式分别计数。公开成功证据覆盖 3/5 项。

## 本机环境

- Git 2.54.0.windows.1，GitHub CLI 2.96.0。默认 Python 3.14.9 可用，起初该解释器运行 `-m pytest --version` 返回 1。已在仓库外的 E 盘创建 Python 3.12.14 专用虚拟环境，实际运行 `-m pytest --version` 返回 `pytest 9.2.0`。
- 新检出时 PATH 没有 Lean、Lake 或 Elan，主工程没有 `.lake/` 或 `.olean`。两个工具链文件均锁为 Lean 4.36.0。主工程使用路径依赖，原始 Git manifest 锁 Mathlib 为 `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`。
- 14:58 日本时间，官方 Lean 压缩包仍在下载。Mathlib 经 Python HTTPS 与 curl 访问 codeload 均在 TLS 握手失败，已转用 Git 协议通过 HTTPS 按提交取回依赖。实际恢复进度见本机安装日志。环境安装目录为本机 `E:\科研学术\AI4Math\.tools`。Lean 使用官方 Windows 发行包，Mathlib 源码恢复按仓库的九份归档锁校验。只在实际产出可执行版本或编译产物后标记可用。
- 此检出的 Git 本地排除规则覆盖 `.serena/`、`.lake/`、`.pytest_cache/`、`__pycache__/` 和 Lean 编译文件。P0 不改变项目依赖锁或证明源码。

## 15:05 前的执行计划（待协作者确认）

1. 检查当前 Lean 工程中的 `sorry`、`admit`、自定义 `axiom` 及 `native_decide`，区分实际声明、注释和第三方依赖。用专用 Python 执行仓库现有测试，保存命令、测试数和退出码。
2. 工具链和模块依赖就绪后，在仓库外的隔离构建目录优先构建 `BinaryDeletionFormalization.BD03Exact`。仅当构建成功才运行 `lake env lean BD03FinalAxiomAudit.lean`，核对最终的 `BinaryDeletion.BD03.maxCodeSize_13_4` 及公理列表。BD-05 以同一标准接续。
3. 同一问题最多尝试三次。15:05 收尾时记录最后成功的命令、完整错误和是否真正产生最终定理日志；15:15 前交付独立分支。P1 历史草稿、BD-01 的大证书和已闭合的两个较小实例均无需在本班重做。
