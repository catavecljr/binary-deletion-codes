# 研究方案｜高删除率下的有限长度极值

工作题目为 *Finite Cores and Critical Thresholds for High-Deletion Codes*。主问题是在接收端只保留 $m+1$ 个符号的情况下，码本何时能在 $q$ 个常数码字之外，再容纳给定数量 $k$ 的额外码字。研究重点是临界长度 $N_{m,k}(q)$ 的有限归约、整数边界和构造。二元短码为相邻问题提供已验收的基准，列表问题以局部接收词为对象。

## 初稿审核

| 初稿主张 | 审核与修订 |
| --- | --- |
| 多元码本的精确区间 | 保留两两分配构造和常数词归一化。用有序出现编号给重数计费，把临界长度上界中的总误差从 $\binom{k}{3}m^4$ 降到 $\binom{k}{3}m^3$。精确渐近公式的增长条件由 $m^3=o(q)$ 放宽到 $m^2=o(q)$。公式适用于 $2/\rho$ 非整数的情形，整数分界由有限公式处理。 |
| 最终仿射周期 | 改用精确的有限核心公式，给出所有 $q\ge k$ 的可行性充要判据和一个显式充分起点。最小起点及 $k=3,4$ 的余数类闭式作为接续目标。 |
| 近满重数判据及临界线 | 加入各秩坐标的重数限制，用 $H(j)$ 替换 $j^3$。$q=64,m=4$ 保证至 $r=61$。$q=3r$ 的 $r\ge3$ 已覆盖；在 $q=6,r=2$ 得到 $8\le A_6(6m-2,m)\le10$，并把可能的三、四词缺量压至少数分支。$q=3,r=1$ 可验证三词种子和 $m=2,3$；最终精确值由 Bukh–Ma 保证，全范围上界仍需原证明或补证。 |
| 二元 $2t+4$ 的转折 | 从 Bukh–Ma 与 Kolev 可推出最终为 5。新回放给 $F(6)=5$，并以 $F(4)=F(5)=6$ 作为回归。$t\ge7$ 无例外仍属猜想。 |
| 常量中心和 56 反例 | 共享表格在列表公式中途截断。本包重建了可核对的 $L_y(n,d)$ 口径，给任意中心基本界、$s=1,2$ 的常量中心结果、$d=2s-2$ 入口，以及独立推导的指数列表反例。任意中心的取等与 $s\ge3$ 的分类单列。 |
| 合篇与版本 | 以多元有限阈值作主论点。二元保留解释稳定点的基准和新证据，五个已验收最优值以固定版本引用。发表表项及局部列表材料先留作可复查附件，达到单独的理论门槛后再成稿。 |

数学细节见 [解析证明](PROOFS.md) 与 [局部列表证明](LOCAL-LISTS.md)。已发布的五例为 $M_2(12,3)=12$、$M_2(12,4)=6$、$M_2(13,4)=7$、$M_2(14,5)=6$、$M_2(15,5)=7$。前置发布的冻结提交为 `6d050627fb59495f339af65e9a364f4f48c4afb9`。初稿所述的 987 组构造样例缺逐例输入和回执，本轮实测以包内回执为准。 [v1.0.0](https://github.com/catavecljr/binary-deletion-codes/releases/tag/v1.0.0)

## 工作顺序和验收

| 编号 | 优先级 | 问题与首轮工作 | 交付标准 |
| --- | --- | --- | --- |
| T1 | P0 | 独立复审常数词归一化、加权三排列秩、有限核心的必要性与相反侧拼接、显式起点。先攻击重复核心词、空核心、截短、奇偶步长和整数分界。 | 为主定理留下逐引理证明、参数域及反例核查。用 Burgess 等的 $m=1$ 有向打包结果做归约，用 Bukh–Zhou 的多重排列结果核查重数计费。 |
| T2 | P0 | 求 $k=3$ 的偏移量，从 $m=2$ 起枚举核心长度向量，再提炼关于 $m$ 的闭式。之后推进 $k=4$。证明核心排序、重命名和整体反转的对称归约。 | 每个宣布完成的余数类同时有构造、匹配上界与有限起点。若用计算，给出核心完备枚举或可回放不可行证书。另列已枚举边界、超时和反例。 |
| T3 | P1 | 解决 $q=6,r=2$ 的三词与四词缺量分支。先检查 $m=2$ 时的条件退化，再尝试含参数的统一证明。找回 $q=3,r=1$ 的全 $m$ 上界。 | 每个精确值含直接可验的码字或参数化构造，以及匹配上界。证明任何对 $m$ 的放缩或提取步骤如何改变 LCS 阈值。 |
| T4 | P1 | 确定二元稳定点。从 $t=4,5,6$ 校准，再检验 $t=7,8$ 或候选缩短引理。用三种重量和游程布局逼近统一上界。 | 证明覆盖全部 $t\ge7$，或者给出可复验的六词反例并重新确定目标。有限区间结论列实际覆盖。Bukh–Ma 提供有限例外存在性，定量上界须附可用常数或独立结构论证。 |
| T5 | P2 | 任意二元中心的 $d=2s$ 取等与 $d=2s-2$ 精确族。核对旧 Corollary 2、修订后的适用区间及 56 反例。RS 窗口从随机模型和现有列表恢复归约出发。 | 给任意中心的可证结构，或给低两单位距离时上下界相合的参数族。RS 路线至少有明确半径、失配概率和算法复杂度。 |
| T6 | 并行 | 文献与证书复核。按版本检查 $(8,2)$ 表项，追 Landjev–Haralambiev、2015 学位论文和最新引文。固定代码、日志、哈希和校验方式。 | 逐主张记录一手来源、可比参数、引用版本及待取得材料。每个新计算上界给出独立验证路径，原发布资料通过固定提交引用。 |

T1、T2 应先于论文定稿。T3–T5 按证明产出取舍。若闭式停滞，优先给可验证的偏移向量、严格有效的起点和匹配构造。候选猜想一旦被否证，用反例缩小参数域，并保留构造及筛选依据。

## 计算、形式化与基准

1. **小例先行。** 用枚举保留位置建删除谱，以二维 LCS 或独立位并行 LCS 复核。对 $N_{m,k}$ 的小例核对分配总度、最大度、余数和截断后的词。
2. **参数化搜索。** 每个核心字母的支持大小至少三。以 $\sum_a\min(f_i(a),f_j(a),f_\ell(a))\le m^3$ 和近满缺量为首轮剪枝。先固定重数和支持，再枚举词内顺序。每个删去的分支需有交换论证、秩界、状态等价或机器可复查的无解证明。
3. **二元上界。** 固定 LCS 阈值 $m=t+3$，分别用删除输出装箱和相容图。$t=6$ 的目标是排除归一化四团。结合边数、逐行摘要和码字清单核对替代实现。更大实例用组合剪枝、分片、可复查的搜索树或有独立检查器的 SAT/PB 证明。求解器的 `OPTIMAL` / `UNSAT` 状态供定位，以证书重放闭合上界。
4. **形式化顺序。** 先完成纸面证明和小参照，再形式化常数词替换、带重数的秩单射以及核心插入引理。新证书单独记录格式、版本、样例和校验日志。若上 Lean，复核顶层命题类型、公理输出、证书完整消费，并加损坏证书的拒绝用例。
5. **语义对照。** 所有比较用相同的字母表、定长、任意位置删除和纯插删距离定义。文献的构造下界、松弛上界、精确值、计算未决分别入表。分数 LP 的向下取整可作上界，完整的整数可行码才对应构造下界。

## 主稿、附件和查新

1. 主稿序列为极值模型与相关工作、有限核心精确式、加权上界与精确区间、显式周期与已闭合偏移量、近满重数阈值、二元边界校验。随稿保存构造、删除谱和证书的永久入口。
2. 以 IEEE Transactions on Information Theory 的分析贡献标准校对摘要和引言。投稿检查点为 T1 独立复审、至少一个非平凡 $m\ge2$ 临界族或可迁移的关键引理、逐条学术查新、同版再现材料及作者署名确认。投稿时列已公开的冻结稿、证书及研究方案链接，交代重叠内容，核对届时的期刊政策。 [IEEE TIT 作者指南](https://www.itsoc.org/it-trans/author-info)
3. 列表稿的开题门槛为任意中心的取等理论或 $d=2s-2$ 的精确参数族，错误上界的反例可随该稿组织。RS 研究以自身的半径、窗口下界和算法成果决定是否成稿。
4. 维护 [文献对照](REFERENCES.md) 和 [BibTeX](references.bib)，将查到的同结果和不同参数记入原创性表。正式投稿前对 MathSciNet、zbMATH 及有向打包的引文链补检，明确可访问范围。

## 英文主稿摘要工作稿

We study fixed-length deletion codes in the regime where the receiver retains only $m+1$ symbols. After adjoining all constant words, we characterize the maximum length supporting $k$ additional codewords by a finite family of cores, determined by the symbols shared by at least three of those words. A degree criterion exactly determines the contribution of the remaining symbols. This reduction yields an eventual affine recurrence in the alphabet size with an explicit valid onset. A multiplicity-weighted permutation bound gives matching leading thresholds and exact code cardinalities away from the integer phase boundaries, and a refinement of the permutation ranks gives finite results near maximum multiplicity. For the binary line $n=2t+4$, we give a replayable check at $t=6$ and identify the problem of locating the first permanent stability point.
