# 高删除率码的有限长度极值

第二轮研究入口，更新于 2026-12-06（北京时间）。本项目研究 $q$ 元码的接收端只保留 $m+1$ 个符号时，能容纳 $k$ 个额外码字的临界长度。 [前置成果 v1.0.0](https://github.com/catavecljr/binary-deletion-codes/releases/tag/v1.0.0)

| 阅读入口 | 内容 |
| --- | --- |
| [完整研究计划](PLAN.md) | T1–T6 状态、阶段任务、投稿门槛和验收 |
| [T1 证明稿](PROOFS.md) · [逐引理审阅](T1-REVIEW.md) | 有限核心充要式、加权秩、周期及近满重数 |
| [$m=2,k=3$ 精确式](T2-M2-K3.md) · [独立复核](REVIEW-PR11.md) | 全参数阈值、211 个向量和第二路径的验收回执 |
| [$m=3$ 进展](T2-M3-PROGRESS.md) | 新上界、三个余数的构造、核心规模和周期起点 |
| [局部列表](LOCAL-LISTS.md) · [参考文献](REFERENCES.md) · [BibTeX](references.bib) | 二元局部取等、反例、文献与查新边界 |
| [下一轮交接](ROUND2-HANDOFF.md) · [智能体约定](AGENTS.md) | 授权、首批任务与回写方式 |

## 当前结果

- **已验收。** $N_{2,3}(q)=\lfloor(4q+4)/3\rfloor$ 对所有 $q\ge3$ 成立。三类构造、211 个长度向量和六个无解类型通过维护者独立检查，协作者结果已合入。 [PR #11](https://github.com/catavecljr/binary-deletion-codes/pull/11)
- **本轮新进展。** 对 $m=3$ 得 $N_{3,3}(q)\le2q+5$，周期充分起点为 53，三词最优核心的大小上界为 17。三个余数的匹配上界仍待闭合。
- **二元回放。** $M_2(16,6)=5$，两条全图路径均给 35,750 个顶点、6,884,320 条边及相同摘要。$(18,7)$ 与永久稳定点待证。

## 复现

在检出根目录运行。除最后一条外均使用 Python 3.12 标准库。

```sh
python -B 07-EXTREMAL/results/round2/verify_pr11_independent.py
python -B 07-EXTREMAL/results/round2/verify_m3_progress.py
python -B 07-EXTREMAL/verify_binary.py --all --expected 07-EXTREMAL/binary-receipt.json
python -B 07-EXTREMAL/verify_binary_lcs.py
```

最后一条需要 NumPy 和 Numba，独立以全部词对重建 `(16,6)` 的相容图。实际运行和依赖见 [独立复核](REVIEW-PR11.md)。图顶点按二进制数值排序，邻接行只记向后邻居并按顶点编号写位，每行固定长为 $\lceil V/8\rceil$ 字节且使用小端。回执 SHA-256 用于两条路径的字节序列对照。
