# PR #11 独立复核与验收

审阅的固定提交为 [f997c1c](https://github.com/catavecljr/binary-deletion-codes/commit/f997c1c7e3bde1c31a687039dff4d8f66ff51275)，已由维护者批准并合入 [0b48bd6](https://github.com/catavecljr/binary-deletion-codes/commit/0b48bd6c24b86299e388182ba28f03ea204be908)。复审覆盖原定理、协作者新证明、211 个表项的证据与二元回放。 [GitHub 审阅意见](https://github.com/catavecljr/binary-deletion-codes/pull/11#pullrequestreview-6208293621)

## 数学复审

| 项目 | 核心检查和结论 |
| --- | --- |
| T1 | 逐步追查常数替换、重数编号的三排列秩、核心必要性和可构造的充分性、显式起点的取整。验证端点 $n>m$、空核心、相同短核心以及 $s=0$，在原参数域内通过。 |
| T2 关键三格 | 取三词都写两次的字母 $a$。对任意两词，首首的匹配秩为 1，末末为 2。固定第一词末次及第三词首次，仅切换第二词。若两点均为对角点，同一个未变的坐标 13 必随坐标 23 取 1，又随坐标 12 取 2。矛盾。三格论证成立。 |
| T2 精确式 | 每个共有字母的秩点与其他字母不交。若共有字母数为 $e$、双写于至少两词的有 $b$ 个、全双写的有 $f$ 个，则 $e+b+f\le8$。结合 $b\le e,f\le1$，总超额不超过 4。三个余数的种子与拼接均通过。于是 $N_{2,3}(q)=\lfloor(4q+4)/3\rfloor$，并有 $A_6(10,2)=8$。 |
| 写法修正 | 将归纳构造的“无环多重图”改为“无自环多重图”。允许平行边及圈，且每条边的两个端点不同。 |

## 独立计算

1. 从 PR 固定 SHA 的源归档提取文件，独立计算 Git blob 哈希，与 PR 列出的 55 个改动文件逐一匹配。下载 PR 最终运行的两份工件并核对 ZIP 的 SHA-256。对 cores 的 16 个步骤及 binary 的 3 个步骤回读真实退出码，核对全部 38 个输出流及其摘要。九张核心表和二元见证与 Git 固定文件逐字节相同。 [托管工件独立回执](results/round2/pr11-hosted-intake.json) · [GitHub 原运行](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47596927492)
2. 新编位串 LCS 检查器验证 211 个长度向量和 47 个正剖面的见证。对 6 个负剖面，用逐前缀生成法重证：任何完整词开始时序列为空，每次新完成的长度三子序列若与前一行冲突即剪掉。剪枝不能移除可行终态。只在第一词对相同重数向量的字母做同步改名。完整枚举的首词数和可行前两词数留在回执。最后代回度约束，验证 $3\le q\le90$ 的临界长度可行及再长一位不可行。 [独立验证器](results/round2/verify_pr11_independent.py) · [完整回执](results/round2/pr11-independent.json)
3. 重新运行 T1 的 2,804 个度向量、7,620 个整数边界校验及 T2 的显式构造。$q=5$ 的三词删除谱大小为 27、16、16，交集全为 0。另在 Windows Python 3.12.10 以标准库回放 $(12,4),(14,5),(16,6)$，再以 NumPy 2.5.3、Numba 0.67.0 重建 $(16,6)$ 全图。两路均给 35,750 顶点、6,884,320 条边、同一行摘要 `8d58e268c38aebc7d242c2596a2a3606f38079dee59dd5cb8a7a5cdd952e71ed`。 [前置计算记录](binary-receipt.json)

在仓库根目录复跑本轮独立入口。

```sh
python -B 07-EXTREMAL/results/round2/verify_pr11_independent.py
python -B 07-EXTREMAL/results/round2/verify_m3_progress.py
python -B 07-EXTREMAL/verify_binary.py --all --expected 07-EXTREMAL/binary-receipt.json
python -B 07-EXTREMAL/verify_binary_lcs.py
```

解析上界、实例回放与文献优先权分别记录。$m=2,k=3$ 的验收已闭合。新推导的 $m=3$ 上界和缩减核心规模留待协作者反向复核，后续途径已写入 [完整研究计划](PLAN.md)。
