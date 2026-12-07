# 十二与十四字母的四词阈值在四支持字母数受限时的精确值

对四条等长词，记 $N^{(\le b)}(q)$ 为每个字母在每行至多出现四次、六对 LCS 至多四、且四行共有的字母至多 $b$ 个时的最大长度。则

$$
N^{(\le b)}(12)=34\quad(0\le b\le4),\qquad
N^{(\le b)}(14)=39\quad(2\le b\le4).
$$

**下界。** 十二字母的长度 34 构造没有四行共有字母。十四字母的长度 39 构造仅有两枚四行共有字母，其行重数分别是 $(4,4,1,1)$ 与 $(1,1,4,4)$。每组词的六对 LCS 均恰为四。程序直接读取下列原词，逐行统计重数，并以普通前缀动态规划和匹配位置序列的最长严格递增子序列分别复算。后者按左词位置递增、同一左位置对应的右位置递减排列，由此严格递增序列恰对应同时严格前进的匹配。[十二字母的四条词](results/issue16-four-certificates/support3-even.jsonl) · [十四字母的四条词](results/issue16-four-remaining/cross-witnesses.jsonl)

**上界。** 十二字母长 35、十四字母长 40 若有解，前轮分别证明至少四枚字母在四行都出现。恰四枚时，完整频数普查和已验证的否定投影分别留下 63、51 张表。此次将全部 114 张原表逐项送入四行共享次序编码。四行的实际次序一定给出所有匹配的高度赋值；去掉支持至多二的字母只会放宽必要条件。每一项均有独立验证的不可满足证明。原始公式、DRAT、版本、命令和状态行按原表编号归档。对更长的词同时截短不会增加共有字母数，所以两个排除覆盖全部更长的词。[十二字母的少高归约](M4-FOUR-TWELVE.md) · [十四字母的少高归约](M4-FOUR-REMAINING.md) · [恰四枚时的普查与覆盖](M4-FOUR-SHARED-ORDERS.md) · [114 项原始判定](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47792018071/artifacts/16047660853)

据此，无附加条件的长度 35 或 40 见证都至少有五枚四行共有字母。对应的一般区间为 $34\le N_{4,4}(12)\le35$ 和 $39\le N_{4,4}(14)\le40$。在十四字母限定模型中，$b=0$ 的已知值是 38，$b=1$ 留在 38 与 39 之间。[三支持情形](M4-FOUR-SUPPORT-THREE.md)

**可用于更大字母表的必要条件。** 在任意至少四行的系统中任选四行，保留 $s=12$ 或 $14$ 枚字母。令 $m_s$ 分别为 35、40。设保留后各行的长度为 $n_i$，高列集合 $H$ 是在所选四行都出现的字母。若各行 $n_i\ge m_s$，则任取满足 $|H\setminus D|\le4$ 的 $D\subseteq H$ 和映射 $f:D\to\{1,2,3,4\}$，总有一行 $i$ 满足

$$
\sum_{a\in D:\,f(a)=i} c_{i,a}>n_i-m_s.
$$

其中 $c_{i,a}$ 是字母 $a$ 在该行的重数。否则从第 $f(a)$ 行删去该字母的全部出现，剩余各行仍有至少 $m_s$ 项，共有字母至多四枚，再截成相同长度即与上界矛盾。这条必要条件允许在不同的行削去不同的共有字母。

**复跑。** 从仓库根目录创建 `evidence/`，运行 `python -B 07-EXTREMAL/results/issue16-four-high-open/cap_verify.py witnesses`。输出 `witnesses.json` 包含全部八条词、重数、共有字母及两种方法核对后的六对 LCS。上界按 `physical.json` 的 38 个原包分别下载，或把已保存的 ZIP 放入 `archives/`。使用工作流固定的 drat-trim 版本逐分片运行 `cap_verify.py proof 0` 至 `proof 37`。程序重建每份 DIMACS，并核验物理原件、证明和重新检查的状态行。若原工件过期，可用源列表及原批次的 `open_tables.py solve` 重新求解。[原件 SHA-256 与表号](results/issue16-four-high-open/physical.json) · [复跑脚本](results/issue16-four-high-open/cap_verify.py)
