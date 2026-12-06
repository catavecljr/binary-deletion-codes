# Issue 14 的复审、构造与机器证据

起点 [fe6b13c](https://github.com/catavecljr/binary-deletion-codes/commit/fe6b13ce64f78626ea3af29aa8571ab82aa11469) 与开工时的集成分支相同。[任务单](https://github.com/catavecljr/binary-deletion-codes/issues/14) · [首项实核回执](https://github.com/catavecljr/binary-deletion-codes/issues/14#issuecomment-7453971495) · [前轮独立验收](https://github.com/catavecljr/binary-deletion-codes/blob/fe6b13ce64f78626ea3af29aa8571ab82aa11469/07-EXTREMAL/REVIEW-PR13.md)

| 结论或问题 | 可核查依据 |
|---|---|
| 三重数任意词数的精确式、稳定性、临界抽样与起点 | [逐项复审，充分范围改进到 $q\ge5C+3k$](../../REVIEW-M3-ALL-K.md) · [度至多二的切换超图](residues.py) · [五字母下界和窗口的直接检查](local_audit.py) |
| 两个独立构造及四点首点 | [造词及传统 LCS 动态规划](examples.py) · [四点最早起点 20，19 字母最大长度 36](../../FOUR-POINT-ONSET.md) |
| 四重数七个正收益型；允许高支持的 $E_4(k)=16C$ | [单字母矩阵逆向实现与分型证明](../../M4-RANK.md) · [C++ 穷举](m4_rank.cpp) · [真实词核验及高支持检查](rank_realization.py) |
| $m=2,\lambda=2$ 的严格改进 | [共享三元组的五行构造与两层放大](../../SHARED-TRIPLES.md) · [局部词与预算](book.py) · [整模板检验](build_book.py) |

**独立造词。** examples.py 不导入原生成器。检查四点 $(k,q)=(4,37)$ 的余量 2 与 $(8,314)$ 的两个窗口。后例两个窗口都实际切换，顶点 3 在两窗中同时参与。用穷举互异边子集选切换，用三元组到短角色槽位的增广路匹配平衡短行。各段按取负的导数排序，随后贪心配对剩余度最大的两点，用互逆顺序置入边字母并截齐。还独立生成 $(4,20),(4,21)$。每份完整 JSON 均含全部额外词、切换边、核心长度、补度图及逐对 LCS；相应字母表的常数词隐式加入。

**复跑。** GitHub 托管 Ubuntu 24.04，Python 3.12 和 C++17；无 Lean 依赖。每项作业各写 receipt.json，内有实际 HEAD、工作目录、环境、命令参数、数字退出码和每个原始输出流的 SHA-256。工件以 ZIP 的 SHA-256 校验，已归档的下载元数据和原始输出在 [evidence](evidence) 下。核心枚举有 64 位无符号计数，单张像集在 64 位掩码内。使用以下命令从仓库根目录分别复跑。

~~~sh
python -B 07-EXTREMAL/results/issue14/replay.py ranks /tmp/issue14-ranks
python -B 07-EXTREMAL/results/issue14/replay.py review /tmp/issue14-review
python -B 07-EXTREMAL/results/issue14/download_run.py 47625361369 /tmp/issue14-archive
~~~

[首个证据提交 9076592](https://github.com/catavecljr/binary-deletion-codes/commit/9076592690f6d01f7aa3c7e8852c0a6ae6de60c8) 的[两个托管作业](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47625361369)完成 7 型矩阵与七组实际三词、5,618 张两词矩阵、5 至 7 点窗口及 5,044 个专用余数调节实例。[ZIP 与摘要](evidence/9076592690f6d01f7aa3c7e8852c0a6ae6de60c8/artifacts.json) · [秩矩阵回执](evidence/9076592690f6d01f7aa3c7e8852c0a6ae6de60c8/ranks/receipt.json)

[源码 f2bd43f](https://github.com/catavecljr/binary-deletion-codes/commit/f2bd43f9b8c0543f0aa5c5a2552605b3483c70e0) 的[两项完整运行](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47626030775)生成了[四点余量 2 的全部词](evidence/f2bd43f9b8c0543f0aa5c5a2552605b3483c70e0/review/k4-q37.json)、[跨窗八点的全部词](evidence/f2bd43f9b8c0543f0aa5c5a2552605b3483c70e0/review/k8-q314.json)及[76 行模板摘要](evidence/f2bd43f9b8c0543f0aa5c5a2552605b3483c70e0/review/book-76.stdout)。模板的 2,850 对 LCS 均至多 2，684 对同部行字母表不交。[ZIP 与 SHA-256](evidence/f2bd43f9b8c0543f0aa5c5a2552605b3483c70e0/artifacts.json)

[源码 2e63649](https://github.com/catavecljr/binary-deletion-codes/commit/2e636499598cc3aa8a54b11174063330a0b33a24) 的[十项托管作业](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47626521345)包括七个四点分片、合并及两项常规重放。[49 张板及中间筛选的十个全局向量](../../Q19-RANK-BOARDS.md) · [逐布局原始合并结果](evidence/2e636499598cc3aa8a54b11174063330a0b33a24/join/join.stdout) · [工件校验表](evidence/2e636499598cc3aa8a54b11174063330a0b33a24/artifacts.json)

[源码 8554a37](https://github.com/catavecljr/binary-deletion-codes/commit/8554a37895a2fb11ff0238ebcb81e3a8d3919489) 的[托管重放](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47627157514)把前一步的十个通过向量各抽取一个带标记的有序重数谱，求解器均报不可行。其范围仅是这十个抽样。该运行还直接检查 19 字母的长度 36 下界和 $A_6(22,4)$ 的正侧。[SAT 原始状态](evidence/8554a37895a2fb11ff0238ebcb81e3a8d3919489/join/bounded-search.stdout) · [长度 36 完整见证](evidence/8554a37895a2fb11ff0238ebcb81e3a8d3919489/review/k4-q19-lower.json) · [ZIP 清单](evidence/8554a37895a2fb11ff0238ebcb81e3a8d3919489/artifacts.json)

[源码 a7eccb5](https://github.com/catavecljr/binary-deletion-codes/commit/a7eccb5f09481b8e689d17562702ca6dc43c184e) 的[十项托管作业](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47627800577)完成了最后的全量排除。单 1133 的两种强制角均无法填板。纯双标记有 40 个弱面单独可行，5,688 个跨面配对全被排除；混合双标记的 864 个弱面均被排除。[单标记原始日志](evidence/a7eccb5f09481b8e689d17562702ca6dc43c184e/review/single_anchor.stdout) · [双标记合并](evidence/a7eccb5f09481b8e689d17562702ca6dc43c184e/join/cross-face-results.stdout) · [十份工件及 SHA-256](evidence/a7eccb5f09481b8e689d17562702ca6dc43c184e/artifacts.json)

[证明提交 3aa8bc7](https://github.com/catavecljr/binary-deletion-codes/commit/3aa8bc746a0f208077d67c62ac05b798fd78e3a9) 的[十项托管作业](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47628592044)共执行 130 个记录步骤，数字退出码均为 0。十份 ZIP 合计 289 个成员；下载器逐一核对了 GitHub 的 ZIP SHA-256、检出 SHA、文件名和成员摘要。对于新的充分起点，另验了 5 至 8 点的 26 组实际码及全部词对。排除程序另取三个真实三词例作正例校准，共核查 664 组位置选择；占 27 格与占 26 格的两个实例均通过了用于最终排除的 C++ 程序。[独立构造与逐例 LCS](evidence/3aa8bc746a0f208077d67c62ac05b798fd78e3a9/review/examples.stdout) · [正例校准原始输出](evidence/3aa8bc746a0f208077d67c62ac05b798fd78e3a9/join/actual-word-controls.stdout) · [跨面配对原始输出](evidence/3aa8bc746a0f208077d67c62ac05b798fd78e3a9/join/cross-face-results.stdout) · [命令、版本、退出码与流摘要](evidence/3aa8bc746a0f208077d67c62ac05b798fd78e3a9/join/receipt.json) · [十份 ZIP 及 SHA-256](evidence/3aa8bc746a0f208077d67c62ac05b798fd78e3a9/artifacts.json)

**覆盖边界。** 四点的最早起点已确定，$k\ge5$ 的逐个最早起点待定。四重数定理确定不等长的净收益及一类等长构造，尚无所有等长参数的阈值。二重数临界右侧的下极限有严格改进，一般极限和匹配上界仍缺证明。
