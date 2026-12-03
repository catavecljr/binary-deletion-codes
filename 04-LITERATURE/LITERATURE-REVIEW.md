# 文献档案 · 2026-12-03

本项目的二元、定长、任意位置删除、唯一恢复模型等价于码字间的 `LCS < n−t`。若距离仅计插入和删除，等长词的距离是 `2(n−LCS)`，故最小距离至少为 `2t+2`。也检索了这套等价记号。以下表格是从能取得的原文核对出的同参公开界。

| 命题 | 前人构造下界 | 前人上界 | 当前目标 | 原文 |
|---|---:|---:|---:|---|
| BD-01 (12,3) | 12 | 16 | 12 | Weindel–Heckel，Table 2，三删除栏，n=12 |
| BD-02 (12,4) | 6 | 10 | 6 | Kolev 会议论文，p. 136，Table 1 |
| BD-03 (13,4) | 6 | 14 | 7 | 同上 |
| BD-04 (14,5) | 5 | 10 | 6 | 同上 |
| BD-05 (15,5) | 6 | 14 | 7 | 同上 |

## 原文与引用链

- Emil Kolev，2016，*Optimal Binary t-Deletion-Correcting Codes*，45th Spring Conference of the Union of Bulgarian Mathematicians，pp. 135–139。Table 1 四行与上表一致，另给 (12,3) 为 11–22。正文 p. 136 定义 `L₂(n,t)` 为最大值，摘要的 “minimum” 与正文矛盾。摘要对 (9,3) 的写法也与正文的 (9,2) 不符。该文证明的 (10,2) 与本项目参数不同。常数词基本码归约见 pp. 136–137。表注明引自 K. Landgev 2015 年 Sofia University 硕士论文，原论文尚未取得。 [会议原文与 Table 1](https://www.math.bas.bg/~smb/2016_PK/tom_2016/pdf/135-139.pdf#page=2)
- Emil Milanov Kolev，2016，*On the cardinality of optimal t-deletion-correcting binary codes of length 2t+3*，*Global Journal of Pure and Applied Mathematics* 12(1)，243–251。Theorem 1 中 `M₂(2t+3,t)=5`（t≥2），另有 (5,1)=6。定义相同，五个目标均在该长度族之外。 [期刊原文与 Theorem 1](https://www.ripublication.com/gjpam16/gjpamv12n1_20.pdf#page=2)
- Franziska Weindel 和 Reinhard Heckel，*LLM-Guided Search for Deletion-Correcting Codes*。TMLR 2026 年 6 月刊本，arXiv v1 发布于 2025-04-01，v2 发布于 2026-06-05。Table 2 中 n=12、s=3 的 OnlineMIS 与 ReduMIS 都构造出 12，ILP 可行值为 11，上界栏为 16，LP 上界同为 16。Table 2 的两删除栏和 Table 3 的四元编辑码均是其他算例。 [刊本 PDF](https://openreview.net/pdf/3877b05d22c2dc202b1750b4a1ecf7b3aaafbf50.pdf#page=8) [arXiv v2 Table 2](https://arxiv.org/html/2504.00613v2#S5.T2) [版本记录](https://arxiv.org/abs/2504.00613)
- I. Landjev 与 Kr. Haralambiev，*On Multiple Deletion Codes*，Serdica Journal of Computing 1(1)，13–26。Weindel–Heckel 文献 29 引该文并在 Table 2 转录 (12,3) 的构造基数为 10。Kolev 的 2016 会议文献写 2006 年，Serdica Math. J. 论文和 Weindel–Heckel 写 2007 年。可见摘要涉及 `t=2,3,4,5`，原表与递推上界尚未核到，故其结果保留为待查。 [Weindel–Heckel 引用](https://arxiv.org/html/2504.00613v2#S5.T2) [Kolev 后续参考文献](https://www.math.bas.bg/serdica/2016/2016-277-286.pdf#page=11)
- Aniruddh Pandav 与 Rajshekhar V Bhat 的 2026 年 2 月预印本，以同类 LCS 兼容图和启发式团搜索构造码。Table I 的 n=12–14 是二删除。Table II 列出的三删除与四删除只到 n=11，五删除未列。 [原预印本](https://arxiv.org/abs/2602.08952) [原文 Table II](https://arxiv.org/html/2602.08952v1#S5.T2)
- Helberg 与 Ferreira 的 IEEE 2002 原文给出数论构造。Sima 与 Bruck 的 IEEE 论文讨论渐近冗余。Yasunaga 2024 的插入删除上界适用同一距离，代入其 Theorem 2 后五组上界分别为 104、42、66、46、73，均宽于上表。这三个来源未提供本任务的精确结论。 [IEEE Xplore](https://ieeexplore.ieee.org/document/971760/) [Caltech 原文记录](https://authors.library.caltech.edu/records/2b9rp-5tt90) [Yasunaga Theorem 2](https://link.springer.com/article/10.1007/s10623-023-01342-1)
- Houghten 的 *Optimal Binary Edit-Metric Codes* 与 Yeung 的编辑距离表涉及计替换的度量。本文献筛查将该类表留为模型差异线索，未直接拿来对照删除码精确值。 [Houghten 表](https://cosc.brocku.ca/~shoughten/binaryedit.html) [Yeung 的距离定义](https://abrahamyeung.com/edit-codes/)

## 检索记录与覆盖

用三篇题名、作者、`L₂(n,t)`、`M₂(n,t)`、`binary deletion correcting exact maximum`、`LCS maximum clique` 与五组短长度/删除次数的组合检索，沿 Kolev Table 1 和 Weindel–Heckel Table 2 的引文追溯。Firecrawl 的会议论文 PDF 与独立 Web 原文核对一致，题名检索的空结果另用公开搜索补齐。arXiv 和刊本比对已完成。IEEE Xplore 可定位相关既有工作。Google Scholar 结果页和 zbMATH 查询页未能读取，使用题名域限定检索补查但覆盖仍有限。MathSciNet 入口可达，未取得订阅检索结果。Landjev–Haralambiev DOI 跳转与期刊站未提供可读全文。后续优先补查它与 2015 年硕士论文，再追两者的引用链。

