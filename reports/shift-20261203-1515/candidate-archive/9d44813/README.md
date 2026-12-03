# 论文修订候选的总归档核验

受检提交为 `9d44813b46f8a043afc9858f045692a8ceb630f4`。GitHub 托管运行在北京时间 2026-12-03 20:29 完成。五组 Lean 审计、Python 和论文材料、最终归档均来自该运行的第一次尝试。[运行](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47084728435) · [打包作业](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47084728435/job/144252217413)

| 文件或范围 | 实测结果 |
| --- | --- |
| 分发文件 `candidate-9d44813b46f8a043afc9858f045692a8ceb630f4.tar.gz` | 10,320,218 字节，SHA-256 为 `1ee3518772e11c06acd325ec76a5e401c0d3d4433cf1252bcc3446d90379d586`。[打包作业给出的 SHA256SUMS](SHA256SUMS) |
| GitHub 下载的外层 ZIP | 10,320,682 字节，SHA-256 为 `8192257c4dc7e77fa1159967b7510c77e8610ac4b5a7f686043712ac8aec313a`，匹配 GitHub 元数据。[下载附件](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47084728435/artifacts/15718502075) |
| 内部文件与源码 | `FILES.sha256` 中 1,194 项全部匹配。归档的 1,097 个源码条目与该提交的路径、Git blob 和可执行标记一致。顶层复现说明也与源码中对应文件一致。[实际命令、退出码及摘要](distribution-check.log) |
| 五份 Lean 回执和一份材料回执 | 六份独立 ZIP 的 SHA-256 均匹配 GitHub 元数据。六个 `head.txt` 均为受检提交，包内清单全部匹配。总归档中对应的全部 95 个文件与这些独立附件一致。[逐项复核](individual-receipts.json) |
| 修订论文 | 归档内源稿与候选的 `paper/manuscript.md` 相同。六页 PDF 的 SHA-256 为 `994cede3563e6d3a0575b6a0603113b55015b74f1611fb5ce41bbeb79e248e81`。[PDF 和 Python 回放](../../candidate-materials/9d44813/) |

## BD-01 最终审计

20 个分片全部通过。最终作业的基础目标构建和 `lake env python -B -u …/replay.py audit --bundle …/verified` 均实录退出 0。该命令核对分片、组装定理、运行 Lean 审计驱动并检查子进程的退出状态。类型由同次 Lean 输出摘出。[实际命令](../../candidate-lean/9d44813/BD01/commands.log) · [审计驱动](../../candidate-lean/9d44813/BD01/driver.lean) · [完整原始输出](../../candidate-lean/9d44813/BD01/axioms.log)

```text
BinaryDeletion.BD01.maxCodeSize_12_3 : BinaryDeletion.maxCodeSize 12 3 = 12
'BinaryDeletion.BD01.maxCodeSize_12_3' depends on axioms: [propext, Classical.choice, Quot.sound]
```

[五份最终类型、公理与命令](../../candidate-lean/9d44813/)对应 Lean 结构化证书。独立 Python 验证器重放了五棵冻结字节树，节点数依次为 1,990,243、75、9,548、48、2,668。[源格式与发布验收范围](../../../../05-LEAN/RELEASE-ACCEPTANCE.md)

## 从仓库重新核验

在包含候选提交的 Git 检出根目录使用 Python 3.11 或更高版本及具有 Actions 附件读取权限的 GitHub CLI。给出仓库外目录；下面的命令会下载缺少的 ZIP，再核验压缩包、源码、六份回执、论文和复现说明。

```sh
python -B reports/shift-20261203-1515/candidate-archive/verify.py 9d44813b46f8a043afc9858f045692a8ceb630f4 47084728435 ../archive-9d44813 --download
```

旧候选 `12650d7` 的原始附件、分发摘要与检验结果[单独保存](../12650d7/)。
