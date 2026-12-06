# 高删除率码的有限长度极值

2026-12-06 研究方案与开工包。主线研究 $q$ 元码在只能保留 $m+1$ 个符号时，允许 $k$ 个额外码字的临界长度。已有二元五例给相邻极值线提供求解和复现基准。 [前置成果 v1.0.0](https://github.com/catavecljr/binary-deletion-codes/releases/tag/v1.0.0)

| 阅读入口 | 内容 |
| --- | --- |
| [研究方案](PLAN.md) | 初稿审核、英文摘要、任务 T1–T6、验收与主稿结构 |
| [证明稿](PROOFS.md) | 加权三排列界、有限核心精确式、显式周期与近满重数 |
| [局部列表](LOCAL-LISTS.md) | 二元接收词取等子族及指数列表反例 |
| [文献](REFERENCES.md) · [BibTeX](references.bib) | 一手定理对照、版本、查新缺口 |
| [协作交接](HANDOFF.md) · [智能体约定](AGENTS.md) | 授权、首轮任务、回执要求及智能体启动提示 |

## 结果状态

- **T1 已逐项复审。** 固定 $m,k$ 的有限归约与显式周期起点、加权三排列界、近满重数判据均在原稿参数域内通过。参见[独立推导和整数边界](T1-REVIEW.md)。
- **T2 在 $m=2,k=3$ 已闭合。** 对每个 $q\ge3$，$N_{2,3}(q)=\lfloor(4q+4)/3\rfloor$。三个余数类都有起点构造与匹配上界。[证明与构造](T2-M2-K3.md) · [211 个核心长度向量、托管回执与复跑命令](results/issue10/README.md)
- **已完成有限回放。** $M_2(16,6)=5$。比较全部 35,750 个候选的相容关系，删除球法与位并行 LCS 均得 6,884,320 条边和相同全行摘要。纯 Python 重放排除四个额外词并校验五词见证。两组较短二元值和小规模多元、局部列表亦通过核对。
- **待证。** $k=3,m\ge3$ 与 $k=4$ 的偏移和最小起点、$q=6,r=2,m\ge3$ 的分类、$q=3,r=1$ 的全 $m$ 上界、二元 $t\ge7$ 的统一排除。优先权仍待文献核查。

## 复现

从检出的仓库根目录执行。前两条使用 Python 3.12 标准库。

```sh
python -B 07-EXTREMAL/verify_small.py
python -B 07-EXTREMAL/verify_binary.py --all --expected 07-EXTREMAL/binary-receipt.json
python -B 07-EXTREMAL/verify_binary_lcs.py
```

第三条用位并行 LCS 逐对重建 `(16,6)` 的图，需要 NumPy 和 Numba。实测是 Windows、Python 3.12.10，NumPy 2.5.3、Numba 0.67.0。二元主回放含 $n=12,14,16$ 三组，实测约 26 秒。位并行第二实现约 6 秒。复现输出见 [二元回执](binary-receipt.json)、[独立 LCS 回执](binary-lcs-receipt.txt) 与 [小例回执](small-receipt.txt)。

图顶点按码字二进制数值递增排列，排除与常数词冲突的重量。回执的 SHA-256 对所有邻接行拼接计算，每行只存向后邻居，按顶点编号作为位编号，长度为 $\lceil V/8\rceil$ 字节且使用小端。验证器逐行重建并重放无团判断，摘要用于两条重建路径对照。
