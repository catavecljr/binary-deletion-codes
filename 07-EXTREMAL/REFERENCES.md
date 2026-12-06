# 文献与优先权核查

本表按 2026-12-06 可读的一手材料整理，配套 [BibTeX](references.bib)。比较时固定码字长度、接收长度、字母表、纯插删距离以及是否允许重复字母。保留每篇文献的版本，在稿件中区分原作者结论与本项目推论。

| 文献 | 应当准确引用的内容 | 本项目比较点 |
| --- | --- | --- |
| Burgess、Danziger、Horsley、Javed，*Packing designs with large block size*，arXiv v2，§4、Theorem 4.3。[原文](https://arxiv.org/html/2410.22607v2) | 大块有向打包及其与无重复符号码的关系。定理中 $v$ 为字母表、块长 $k$ 为词长、$n$ 为块数。 | 令本项目 $m=1$，去掉常数词后的词无重复字母，且任一有序对最多出现一次，此时准确对应 $\mathrm{DPDN}(q,n)$。凡落在他们定理范围的结论按已知结果引用。重点核查 $m\ge2$ 的精确分解和有效起点。 |
| Beame、Blais、Huynh-Ngoc，*Longest Common Subsequences in Sets of Permutations*，2009。 [原文](https://arxiv.org/abs/0904.1615) | 三排列的 $1/3$ 指数界的早期来源及多排列构造。 | 三坐标秩法有先例。沿该文引文追溯 Beame–Huynh-Ngoc 的早期引理，核对正式稿归属。 |
| Bukh–Zhou，*Twins in words and long common subsequences in permutations*，Lemma 5 与 §2 多重排列。 [原文](https://arxiv.org/html/1307.0088) | 给同字母的各次出现编号，把多重排列转为排列。 | 本项目用三词的逐符号最小重数选取子词，以已知引理控制全部重数，再作覆盖三元组的计费。另查近满重数的秩坐标限制是否已有同形式。 |
| Bukh–Ma，*Longest common subsequences in sets of words*，SIAM J. Discrete Math. 28(4)，2042–2049，Theorem 1。 [原文](https://arxiv.org/html/1406.7017) · [刊本](https://doi.org/10.1137/140975000) | 字母表大小 $a$、词数 $a+h+2$ 时，LCS 下界为 $n/a+c n^{1-1/h}$，在该定理的足够长条件下成立。 | 取 $a=2,h=2$ 给六词的最终排除。取 $a=3,h=2$ 给 $q=3,r=1$ 中七词的最终排除。两处均要另证有限稳定点。 |
| Kolev，*On the cardinality of optimal t-deletion-correcting binary codes of length 2t+3*，2016，Theorem 1。 [原文](https://www.ripublication.com/gjpam16/gjpamv12n1_20.pdf) | $M_2(2t+3,t)=5$，$t\ge2$。另有 $t=1$ 的例外。 | 证明 $2t+4$ 的下界时引用其五词构造，并给公共尾符的 LCS 等式。 |
| Kolev，*Optimal Binary t-Deletion-Correcting Codes*，2016，Table 1。 [原文](https://www.math.bas.bg/~smb/2016_PK/tom_2016/pdf/135-139.pdf#page=2) | 老表中 $(12,3):11\!-\!22$、$(12,4):6\!-\!10$、$(13,4):6\!-\!14$、$(14,5):5\!-\!10$、$(15,5):6\!-\!14$。正文含归一化相关讨论。 | 表注明 2015 年 Landgev 学位论文。五例冻结结论的优先权仍需追这个一手来源，并查 Landjev–Haralambiev 论文原表。 |
| Kulkarni–Kiyavash，*Nonasymptotic Upper Bounds for Deletion Correcting Codes*，IEEE TIT 59(8)，5115–5130。 [原文](https://arxiv.org/abs/1211.3128) · [刊本](https://doi.org/10.1109/TIT.2013.2257917) | 删除超图、匹配、整数规划与分数覆盖。 | 独立上界的装箱模型基线。比较计算时分别报告分数上界、整数可行码与闭合上界。 |
| Kong–Tamo–Wei，*Combinatorial Alphabet-Dependent Bounds for Insdel Codes*，IEEE TIT 71(5)，3544–3559。 [原文](https://arxiv.org/html/2408.10961) · [刊本](https://doi.org/10.1109/TIT.2025.3545061) | 字母表依赖的界，含固定词长、固定距离、字母表增长时的渐近结果。 | 本项目中词长相对 $qm$ 保持正比例。逐条检查其有限条件和共同适用区间。 |
| Weindel–Heckel，*LLM-Guided Search for Deletion-Correcting Codes*，TMLR，Table 2。 [刊本 PDF](https://openreview.net/pdf/3877b05d22c2dc202b1750b4a1ecf7b3aaafbf50.pdf#page=8) · [arXiv v2](https://arxiv.org/html/2504.00613v2#S5.T2) | $(12,3)$ 已给构造 12 和上界 16。$(8,2)$ 的 ILP 栏存在与独立重建冲突的值。 | $(8,2)$ 校核给精确 7，原表上界 8 仍有效但宽松，作为可行值的 8 与独立穷举冲突。原始作业的成因待证。 [原协作者的逐边和求解核对](https://github.com/catavecljr/binary-deletion-codes/issues/8) |
| Pandav–Bhat，*Clique-Based Deletion-Correcting Codes via Penalty-Guided Clique Search*，2026。 [原文](https://arxiv.org/html/2602.08952v1) | 兼容图与启发式团搜索的构造基线。 | 论文 Table II 的三删、四删覆盖到 $n=11$。对照算法，不用启发式搜索值作精确上界。 |
| Wachter–Zeh，*List Decoding of Insertions and Deletions*，IEEE TIT 64(9)，6297–6304，arXiv v4 §IV-C Corollary 2。 [原式](https://arxiv.org/html/1701.02612v4#S4.SS3) | 纯删除 Johnson 型表达式。 | 将 $n=45h,s=20h,d\ge32h$ 代入，与指数列表构造逐项对比。 |
| Hayashi–Yasunaga，*On the List Decodability of Insertions and Deletions*，IEEE TIT 66(9)，5335–5343。 [原文](https://arxiv.org/html/1805.06091) | §4.1 和附录 A 比较及审查原公式，Lemma 1 对纯删除的实质适用范围。 | 证明勘误引用该文。本包另外给式值 56 与实际列表大小的直接分离。 |
| Bukh–Guruswami–Håstad，*An improved bound on the fraction of correctable deletions*，Theorem 1。 [原文](https://arxiv.org/html/1507.01719) | 二元正速率码可纠正趋近 $\sqrt2-1$ 的恶意删除比例。 | 选 $0.405$，再用同一多数符号的子码及补尾构造固定接收词。 |
| Yang，*Improved Johnson-type Bounds for Insertion-Deletion Codes*，arXiv v3，Theorem 3.1 与 §5。 [原文](https://arxiv.org/html/2605.25090) | 常重量嵌入和充分大字母表上的局部取等。 | 二元的常量中心、任意中心和局部取等需单独比较。 |
| Kiah–Wei–Zeng，*Exponentially Larger Deletion-Correcting Codes and Constant-List-Decodable Insertion-Deletion Codes*，arXiv v2，2026。 [原文](https://arxiv.org/abs/2609.21395) | 渐近删除码构造和有限列表大小的速率界。 | 将正速率的列表译码声明与本项目固定局部中心的极值区分，核对有重叠的归一化参数。 |
| Banerjee、Con、Wachter-Zeh、Yaakobi，*Decoding Insertions/Deletions via List Recovery*，2025。 [原文](https://arxiv.org/abs/2505.02452) | 插删到列表恢复的算法归约及 RS 译码入口。 | 随机窗口研究的直接算法基线。 |
| Allison–Dix，*A Bit-String Longest-Common-Subsequence Algorithm*，Information Processing Letters 23，305–310。 [作者原文页](https://www.cantab.net/users/mmlist/ll/Publications/1986IPL/) | 按位编码 LCS 动态规划。 | 二元全图第二路径以位并行 LCS 重建，从头比较图摘要。 |

## 仍需补查

- I. Landjev 与 Kr. Haralambiev，*On Multiple Deletion Codes*，Serdica Journal of Computing 1(1)，13–26。已有二手表格与作者发表列表互引，年份有 2006/2007 写法。优先取得带原表的期刊版本和 Kolev Table 1 所引 2015 年 Sofia University 学位论文，记录可比参数和页码。 [前置文献记录](https://github.com/catavecljr/binary-deletion-codes/blob/6d050627fb59495f339af65e9a364f4f48c4afb9/04-LITERATURE/LITERATURE-REVIEW.md)
- 在 Burgess 与 Bukh–Zhou 的被引研究中追四类结果。多重有向打包、允许重复点的序列打包、覆盖多重图的周期极值、固定 LCS 的小码本。现有公开检索为定向核对，尚未完成订阅库的完整查新。
- 核对原仓库 $(8,2)$ 调查的最新回执和论文更正。有多个版本时逐个注明 Table 2 数据及原始工件，避免把历史成因推测写进稿件。 [原复核](https://github.com/catavecljr/binary-deletion-codes/issues/8)
- 期刊准备以现行作者说明为准，版本、资料公开及重叠说明见 [研究方案](PLAN.md)。 [IEEE TIT 作者指南](https://www.itsoc.org/it-trans/author-info)

## 构造主线补充

- Burgess 等 [§4 Lemma 4.1、Theorem 4.3](https://arxiv.org/html/2410.22607v2#S4) 已有低出现次数的定向引理。把三元组当点、顶点当块，每点度三，两个不同点同属至多两个块，因此该引理也能导出所需的段序存在性。比较时须把已知存在性、本文显式排序、可重复局部词和最终精确阈值逐项拆开。继续查广义有向打包、重复点及有序三元组。
- Dan Romik，[Permutations with short monotone subsequences](https://geodesic.mathdoc.fr/articles/10.46298/dmtcs.3421/)，EuroComb 2005。极值排列与一对方形标准杨表的描述已有研究。本文允许重复字母，两侧均取弱单调，需重点对照有限字母数公式、最少标签下的刚性及其删除码应用。还应查重复值的 Erdős–Szekeres 变体、平面分拆与偏序链分解，未确认首创。
- Ron M. Adin、Yuval Roichman，[Enumeration of Standard Young Tableaux](https://arxiv.org/abs/1408.4497v2)。方形计数使用经典 Frame–Robinson–Thrall 钩长公式。计数前须先证明秩可恢复读取顺序。表数与码在等价关系下的轨道数应分别报告。
