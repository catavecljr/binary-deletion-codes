# Issue 12 证据与复跑

StellarMind-sci 以 [7f514f139c3a19b09f4d47332837518e08e42da6](https://github.com/catavecljr/binary-deletion-codes/tree/7f514f139c3a19b09f4d47332837518e08e42da6/07-EXTREMAL) 独立检出，核对时与集成分支相同。[维护者交接](https://github.com/catavecljr/binary-deletion-codes/issues/12#issuecomment-7451631620) · [首项复核回执](https://github.com/catavecljr/binary-deletion-codes/issues/12#issuecomment-7452587584) · [本轮 PR](https://github.com/catavecljr/binary-deletion-codes/pull/13)

| 结论与类型 | 证明或回放 |
|---|---|
| 任意 $k\ge4$ 的 $m=2$ 阈值、局部稳定性、临界点与反演。解析复审及独立构造 | [逐项判断](../../REVIEW-A-E-J.md) · [奇目标 25、41、61 的生成和 LCS 校验](issue12-ae-check.py) |
| $(4,2)$ 正见证与孤立块的全填充障碍。直接词序及有限排除 | [四组秩点及余格](../../J-FOUR-WORDS.md) · [原词秩计算](issue12-j-check.py) · [两个同型跨字母的排除](j_two.py) |
| 右侧曲线。四元构造严格改进下界，单写行二分图改进 $3q<5C$ 时的上界 | [四次导数反号与度平衡](../../QUARTIC-BOUND.md) · [新上界及适用区间](../../J-UPPER.md) |
| 杨表双射、限制支持分解、首次可达及既有定理范围 | [F–I 与文献对照](../../REVIEW-TABLEAUX.md) |
| $E_3(3)=9$，所有 $q\ge3$ 的 $N_{3,3}(q)$。有限覆盖上界及参数化构造 | [完整公式、最小递推起点 8](../../M3-THRESHOLD.md) · [格权证书](../../M3-GRID-WEIGHT.md) · [余数独立排除](../../M3-RESIDUES.md) |

## 二元有限例

$M_2(18,7)=5$。五词为全零、全一、$0^91^9$、$1^90^9$、$(01)^9$。选取所有保留 11 位的位置，所得五个删除球分别有 1、1、8、8、1816 个元素，十个两两交集皆空。上界用常数词归一化：额外词的重量只能为 8、9、10，顶点总数 136,136。边表示未共享长度 11 的输出，或等价地 LCS 至多 10。六词码将迫使归一化图中有四团。

**删除球路径。** 有向邻接行只指向编号较大的顶点。递归生成输出时，各可能的下一位取最早位置，这保留每个可扩展后缀。每个 64 顶点组内按输出建立倒排掩码，逐词去掉所有共用至少一个输出的候选。对最小顶点 $i$ 的每条向前边 $ij$，在两行交集中查找一条边；这恰枚举以 $i,j$ 为头两个顶点的所有四团。133 个半开区间依次覆盖 $[0,136136)$，没有遗漏或重叠。中断后可指定最小顶点区间重放。[首轮全部区间](evidence/issue12-binary18-88ea4ba21268f171b3102bc681534559a1730191/roots.stdout)

**LCS 路径。** 固定第一个词，在表示第二词的二叉树上递推位并行 LCS 状态。前缀 LCS 已超过 10 时，所有后代都可舍去。编号、重量剪枝只删除本行无需表示的词。两条路径均得到 **39,077,152** 条边，SHA-256 都是 `15c6374751f1613c5a22b61a515416fc448e7aa8a32a1bb33cf3614a13c920a8`。按数值递增排列顶点，每行以前向邻居的全局编号置位，小端保存 $\lceil136136/8\rceil$ 字节，全部行连算摘要。[独立全图输出](evidence/issue12-lcs18-9f304a7a8f5d0bbe95539f4d11b58d823b6ec217/independent-graph.stdout)

最终检查器还按“度数、编号”重新定向独立 LCS 图，取每条有向边两端的共同后继，在其中逐点对二分查边。校准要求两条路径都得到 587,992 个三角形、0 个四团。$(16,6)$ 使用冻结全图摘要作正控。有限例只把五词平台的已知区间延伸到 $t=7$；永久稳定点还须控制 $t\ge8$。

## 实际受检提交

每个工件目录的 `receipt.json` 记录受检 SHA、实际工作目录、命令参数、平台、版本、数字退出码和 stdout/stderr 的 SHA-256。二元编译日志另含编译器版本。证据目录保存解包的原始输出；安装、检出及调度日志在关联作业中。

- [88ea4ba 的托管运行](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47615387425) 复跑交接的生成器、首次可达对照、旧八角点预算，校准 $(16,6)$ 并完成 $(18,7)$ 全部删除球分片。[研究回执](evidence/issue12-research-88ea4ba21268f171b3102bc681534559a1730191/receipt.json) · [二元回执](evidence/issue12-binary18-88ea4ba21268f171b3102bc681534559a1730191/receipt.json)
- [9f304a7 的托管运行](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47616164544) 包含 12 个研究步骤及三项二元作业。独立预序矩阵、两套覆盖递归、四元模块和八字母 SAT 见证均可脱离求解器核验。[逐步命令及退出码](evidence/issue12-research-9f304a7a8f5d0bbe95539f4d11b58d823b6ec217/receipt.json) · [两条 SAT 正见证](evidence/issue12-research-9f304a7a8f5d0bbe95539f4d11b58d823b6ec217/search55.stdout) · [全图回执](evidence/issue12-lcs18-9f304a7a8f5d0bbe95539f4d11b58d823b6ec217/receipt.json)

## 复跑入口

[完整证明提交 2760604](https://github.com/catavecljr/binary-deletion-codes/commit/2760604dc42f6089fdf939ae4b18c60900cf38b8) 的[四项托管作业](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47617214997)全部通过。研究作业 15 个子命令、三个二元作业各 3 个子命令，数字退出码均为 0。第三轮四份 ZIP 及前两轮七份 ZIP 均已下载，逐一核对 GitHub 的 SHA-256、成员文件集及所有成员内容，合计 127 个文件。[各 ZIP 下载地址、大小和摘要](hosted-artifacts.json) · [研究回执与 5 份证书的 SHA-256](evidence/issue12-research-2760604dc42f6089fdf939ae4b18c60900cf38b8/receipt.json) · [55 字母完整见证](evidence/issue12-research-2760604dc42f6089fdf939ae4b18c60900cf38b8/q55-optimal.json) · [独立全图与无四团计数](evidence/issue12-lcs18-2760604dc42f6089fdf939ae4b18c60900cf38b8/independent-graph.stdout)

在仓库根目录任选独立的空输出目录。轻量检查只用标准库。

```sh
python -B 07-EXTREMAL/results/issue12/verify_archive.py
python -B 07-EXTREMAL/results/issue12/verify_seeds.py
python -B 07-EXTREMAL/results/issue12/issue12-j-check.py
python -B 07-EXTREMAL/results/issue12/upper.py
```

完整任务在 GitHub 托管 Ubuntu 24.04、Python 3.12 上执行，不启用 Python 优化模式。SAT 用于发现构造。C++ 检查使用 g++、C++20 与 libcrypto；分片界限是最小顶点编号。

```sh
python -m pip install python-sat==1.8.dev24
python -B 07-EXTREMAL/results/issue12/run.py research /tmp/issue12-research
python -B 07-EXTREMAL/results/issue12/run.py binary16 /tmp/issue12-calibration
python -B 07-EXTREMAL/results/issue12/run.py binary18 /tmp/issue12-binary
python -B 07-EXTREMAL/results/issue12/run.py lcs18 /tmp/issue12-lcs
g++ -O3 -march=native -std=c++20 07-EXTREMAL/results/issue12/binary_shards.cpp -lcrypto -o /tmp/issue12-shard
/tmp/issue12-shard 18 1024 2048
```

前轮归档按其原受检版本引用。[v1.0.0 冻结源码](https://github.com/catavecljr/binary-deletion-codes/tree/6d050627fb59495f339af65e9a364f4f48c4afb9) · [Issue 8 文献复核固定报告](https://github.com/catavecljr/binary-deletion-codes/blob/f4b9c7f1067216497b42667da7e91ba78b7286d6/04-LITERATURE/weindel-heckel-8-2/复核报告.md) · [PR 11 正式批准](https://github.com/catavecljr/binary-deletion-codes/pull/11#pullrequestreview-6208293621) · [维护者独立报告](https://github.com/catavecljr/binary-deletion-codes/blob/44c12a684e4618157c3c7dbcf2307ec897290ca1/07-EXTREMAL/REVIEW-PR11.md) · [首轮验收留言](https://github.com/catavecljr/binary-deletion-codes/issues/10#issuecomment-7451378671) · [合并前运行](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47596927492) · [合并后运行](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47606899491)
