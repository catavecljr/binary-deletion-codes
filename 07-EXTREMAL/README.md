# 高删除率码的有限长度极值

**当前协作入口。** PR 15 已合入。StellarMind-sci 负责从下一轮起选择目标、推进执行并合并后续交付，本机负责独立复核和协同整理。[本轮独立验收](REVIEW-PR15.md) · [双机试点](collaboration/README.md)

[Issue 14 复审及机器证据](results/issue14/README.md)包含三重数改进起点、四重数收益与共享三元组构造。

四重数等长端点现有[九字母三词种子及全部三字母平移](M4-THREE-CORES.md)，以及[四词在 29 个字母上的精确长度 73](M4-FOUR-29.md)。两组完整词列均可直接重算逐对 LCS。

构造主线研究入口，更新于 2026-12-06（北京时间）。本项目研究 $q$ 元码的接收端只保留 $m+1$ 个符号时，能容纳 $k$ 个额外码字的临界长度。 [前置成果 v1.0.0](https://github.com/catavecljr/binary-deletion-codes/releases/tag/v1.0.0)

| 阅读入口 | 内容 |
| --- | --- |
| [完整研究计划](PLAN.md) | 主稿、开放问题、阶段任务和验收 |
| [当前交接](NEXT-HANDOFF.md) · [程序](results/structure/) | 协作任务、可执行生成器、检查器与回执 |
| [任意额外词数的精确阈值](STRUCTURE-M2.md) | 秩格稳定性、导数排序、奇偶调节、临界曲线 |
| [杨表与构造自由度](TABLEAUX.md) · [首次可达公式](FRONTIER.md) | 一般参数、取等分类和余数损耗 |
| [T1 证明稿](PROOFS.md) · [逐引理审阅](T1-REVIEW.md) | 有限核心充要式、加权秩、周期及近满重数 |
| [$m=2,k=3$ 精确式](T2-M2-K3.md) · [独立复核](REVIEW-PR11.md) | 全参数阈值、211 个向量和第二路径的验收回执 |
| [$m=3$ 进展](T2-M3-PROGRESS.md) | 早期上界与周期起点，精确值见下文 |
| [局部列表](LOCAL-LISTS.md) · [参考文献](REFERENCES.md) · [BibTeX](references.bib) | 二元局部取等、反例、文献与查新边界 |
| [上轮交接存档](ROUND2-HANDOFF.md) · [智能体约定](AGENTS.md) | 授权、首批任务与回写方式 |

## 当前结果

- **本轮新增，待交叉审查。** [LCS 上限三、任意词数的精确阈值和临界尺度](M3-ALL-K.md) · [生成器与回执](results/lift/) · [PR 13 独立验收](REVIEW-PR13.md)

- **已验收。** $N_{2,3}(q)=\lfloor(4q+4)/3\rfloor$ 对所有 $q\ge3$ 成立。三类构造、211 个长度向量和六个无解类型通过维护者独立检查，协作者结果已合入。 [PR #11](https://github.com/catavecljr/binary-deletion-codes/pull/11)
- **Issue #12 已通过维护者复核。** 任意 $k$ 的 $m=2$ 阈值通过反审，四词局部共存有显式见证，临界点右侧下界和部分区间的上界得到改进。[A–E、J](REVIEW-A-E-J.md) · [四词秩表](J-FOUR-WORDS.md) · [新下界](QUARTIC-BOUND.md) · [新上界](J-UPPER.md)
- **三个额外词，LCS 上限三。** $E_3(3)=9$，所有 $q\ge3$ 的精确阈值均已闭合，最小统一递推起点为 8。[全参数公式与见证](M3-THRESHOLD.md) · [杨表、首次可达及一手文献审阅](REVIEW-TABLEAUX.md)
- **二元有限回放。** 本轮得到 $M_2(18,7)=5$，三次全图重建摘要一致，133 个最小顶点区间排除四团。$t\ge8$ 的永久稳定性仍需证明。[证据索引与复跑命令](results/issue12/README.md)

## 复现

新构造请先按[当前交接](NEXT-HANDOFF.md)复跑。下列命令用于前两轮结果。

在检出根目录运行。除最后一条外均使用 Python 3.12 标准库。

```sh
python -B 07-EXTREMAL/results/round2/verify_pr11_independent.py
python -B 07-EXTREMAL/results/round2/verify_m3_progress.py
python -B 07-EXTREMAL/verify_binary.py --all --expected 07-EXTREMAL/binary-receipt.json
python -B 07-EXTREMAL/verify_binary_lcs.py
```

最后一条需要 NumPy 和 Numba，独立以全部词对重建 `(16,6)` 的相容图。实际运行和依赖见 [独立复核](REVIEW-PR11.md)。图顶点按二进制数值排序，邻接行只记向后邻居并按顶点编号写位，每行固定长为 $\lceil V/8\rceil$ 字节且使用小端。回执 SHA-256 用于两条路径的字节序列对照。
