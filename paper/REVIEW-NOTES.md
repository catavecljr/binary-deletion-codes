# 十条意见的修订记录

| 项 | 处理 |
|---|---|
| 1 | 区分五个无前提的 Lean 最优值定理、五组 Python 原始字节回放，以及额外的 BD-04 Lean 字节回放。归档通过的 `NodeChunks.consumes` 原始类型和标准公理。已触发同一提交的最终联合验证，稿件按通过的证据表述。 |
| 2 | §9.1 增加仓库、固定复现提交、首次冻结发布与校验文件、输入目录、审计报告和完整 clone / checkout / replay 命令。GitHub 固定提交是当前可引用载体。 |
| 3 | 补做五例逐项优先权比较。对 `(12,4)`，Kolev 的已有下界 6 与 Houghten 表推出的上界 6 已足以得到精确值。对其余四例，已核对的公开资料未给出相同上界。K. Landjev 2015 年硕士论文原文仍未取得，全文采用可复核的数学陈述，历史优先权保留。 |
| 4 | 表 1 分列 2007 年两处页码、Kolev 2016 Table 1、Weindel–Heckel 2026 Table 2，定义闭区间和上下界不同的含义。 |
| 5 | §6 明确第一种颜色编号为 1。前缀界是颜色编号，写成零起点索引时才加 1。原算法与证书一致。 |
| 6 | §7.1 说明前序证书每个搜索节点恰好一个标签字节，无文件头或单节点额外字段。 |
| 7 | 实测两个入口的墙钟时间和峰值工作集，并列出 CPU、操作系统、Python 版本与内存配置。数据描述同一台验证机器，Lean 运行以各自回执为准。 |
| 8 | 排除常数词后，量化五例构造的中位游程数和球大小，与有效字及去重候选球比较。保留高游程反例，将观察定位为构造启发。 |
| 9 | Houghten 引用改为可访问的 Brock 大学表名、确切行列、版本定位（访问日期），并说明为何可加入空串。 |
| 10 | 重排为 AMS article 审阅样式，补表号、规范参考文献并提供 LaTeX 源。§9.1 说明 Python、Lean、Mathlib 和运行环境，也区分实际 Windows 测量与 Ubuntu 复现入口。 |

## 优先权证据

- Landjev–Haralambiev 的构造下界见印刷第 20 页，递归上界使用第 24 页的 T 3.6 列。Kolev 的五个区间均来自 2016 年表 1 第 136 页。Weindel–Heckel 在 2026 年发表版表 2 中为 `(12,3)` 列出 12 与 16。 [2007 年论文](https://doi.org/10.55630/sjc.2007.1.13-26) · [2016 年表 1](https://www.math.bas.bg/smb/2016_PK/tom_2016/pdf/135-139.pdf#page=2) · [Weindel–Heckel 表 2](https://arxiv.org/html/2504.00613v2#S5.T2)
- Houghten 的表处理任意不超过指定长度的插入–删除码。核对了二元表第 12 行、第 10 列的精确值 7。没有把只对一般编辑距离或其他码族成立的数值移植进删除码比较。 [原表](https://cosc.brocku.ca/~shoughten/insdel.html)
- 以两个论文英文题名、Landjev / Landgev / Ланджев 和索菲亚大学为线索核查学位论文。Kolev 的两处参考文献可相互印证，尚无可核对的论文原文。 [会议论文文献 10](https://www.math.bas.bg/smb/2016_PK/tom_2016/pdf/135-139.pdf#page=4) · [期刊论文文献 4](https://www.math.bas.bg/serdica/2016/2016-277-286.pdf#page=11) · [索菲亚大学图书馆](https://www.fmi.uni-sofia.bg/en/library)
- 检查了多删除非渐近上界文献作为背景，以及逐组参数的搜索结果。相关的通用不等式与已报告同一参数的精确值应分开看待。 [Kulkarni–Kiyavash](https://arxiv.org/abs/1211.3128) · [Cullina–Kiyavash](https://arxiv.org/abs/1302.6562)

## 复现与证明回执

复现提交为 `9770b9dc6e9997779b1559b3f43a67f058894902`。本机两个入口分别为 7.14 秒 / 108.4 MiB 和 124.79 秒 / 253.7 MiB。数值和原始日志分别见 `paper/evidence/`。BD-04 的 48 字节 Lean 回放已通过。新的联合审计从相同源码提交重建度数、候选、全图和整树并检查最终结论。 [受检整树](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47158177434) · [新联合审计](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47175183012)

GitHub 固定提交、冻结发布和可校验附件可用于复核。复现附件已获得可公开解析的版本 DOI。 [Zenodo 归档](https://doi.org/10.5281/zenodo.24794763)


## 第二轮审阅

| 条目 | 处理 |
| --- | --- |
| 1 | §9.1 列出五项结构化 Lean 定理、五组 Python 原始文件回放、BD-04 原始文件的 Lean 部件和整树回执。写明根截断处归一化及联合运行状态。 |
| 2 | 将 Lean 状态页的「零项」结论明确归到初始快照的历史探测，并链接五项现行定理及三层证据。 |
| 3 | 题名页保留作者姓名，加入 MSC2020 主分类 94B65 和次分类 94B50。单位、通讯作者及公开邮箱、可选 ORCID、资助和利益冲突等待作者确认。 |
| 4 | 以 MIT 发布所列项目代码，以 CC BY 4.0 发布指定码本和证书。保留上游文件原许可，新增两人署名的 CITATION.cff。 |
| 5 | 将 GitHub 审阅版的复现 ZIP 原样归档至 Zenodo，核对附件校验值，并在论文 §9.1 与 GitHub 引用文件中补入版本 DOI。 [Zenodo 归档](https://doi.org/10.5281/zenodo.24794763) |
| 6 | 文献 [5] 明确区分会议论文第 138 页条目 10 与 *Serdica Mathematical Journal* 文章第 286 页条目 4。 |
| 7 | §9.1 明确 v0.1.0 是初始计算快照，复现命令以 9770b9d 固定检出为准。 |
| 8 | Data Availability 正文写出仓库完整 URL、审阅版附件和复现提交链接。 |
