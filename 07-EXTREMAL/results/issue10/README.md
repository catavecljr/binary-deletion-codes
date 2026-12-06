# Issue 10 复跑证据

StellarMind-sci 从集成提交 [0e461aa](https://github.com/catavecljr/binary-deletion-codes/tree/0e461aa5984b44e06a353b4d31aba81933d6340b/07-EXTREMAL) 开工。T1 审阅和本机轻量校验器的受检提交为 [2acd4d4](https://github.com/catavecljr/binary-deletion-codes/commit/2acd4d4b92513416e30e9e73c3f78e80a50c9e82)。在 Windows、Python 3.14.9 上核对了 2,804 个度需求、7,620 个整数长度上界和归一化示例，两次退出均为 0。[实际命令与日志摘要](t1/receipt.json)

两个 GitHub 托管作业均检出 [794c3caba00e3115213247717223cc44b6330da2](https://github.com/catavecljr/binary-deletion-codes/commit/794c3caba00e3115213247717223cc44b6330da2)，使用 Ubuntu 24.04、Python 3.12.16，每个作业限时 25 分钟。13 个核心校验／枚举步骤和 3 个二元环境／核验步骤均退出 0。下方的 JSON 保存逐条命令、运行平台和每个原始输出流的 SHA-256。[cores 作业](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47596306682/job/145913985566) · [cores 回执](cores/receipt.json) · [binary 作业](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47596306682/job/145913985802) · [binary 回执](binary/receipt.json)

| 核心字母数 $e$ | 长度向量数 | 有解／无解约化类型 | 原始向量和逐项见证 |
|---:|---:|---:|---|
| 0 | 1 | 1 / 0 | [e0](cores/e0.json) |
| 1 | 4 | 3 / 0 | [e1](cores/e1.json) |
| 2 | 9 | 6 / 0 | [e2](cores/e2.json) |
| 3 | 17 | 10 / 1 | [e3](cores/e3.json) |
| 4 | 27 | 12 / 3 | [e4](cores/e4.json) |
| 5 | 34 | 8 / 1 | [e5](cores/e5.json) |
| 6 | 38 | 4 / 1 | [e6](cores/e6.json) |
| 7 | 40 | 2 / 0 | [e7](cores/e7.json) |
| 8 | 41 | 1 / 0 | [e8](cores/e8.json) |

共 211 个向量，47 种有解重数类型，6 种无解类型。每个文件的 `vectors` 列出全部排序长度和对应三词，`patterns` 列出约化类型和首个见证或穷尽后的空值。独立动态规划复核每份正见证，并对 $e\le3$ 绕开重数归约直接枚举全部候选词三元组。$4\le e\le8$ 的不可行判定由长度三删除谱枚举器穷尽对应类型。[向量核验输出](cores/vectors.log) · [构造与删除谱](cores/constructions.log) · [交接小例的原始回放](cores/small.log)

### 六个无解类型的另外核查

五个类型有一个三词全双写字母，记作 A。它的两次出现把每词切成前、中、后三段。另一个字母 B 不可能在两词落入同一段，否则共享 BAA、ABA 或 AAB。三词都含 B，故 B 在每词只能占一个段，三段位置构成一个排列。如果 B 在两条词双写，它们必须分别占前段和后段：前段与中段组合会共享 BBA，后段与中段组合会共享 ABB。因此它只出现一次的那条词必须取中段。按这些必要条件枚举段分配，在同一重数类型内可同步改名字母使段排列编号非降。逐段遍历全部多重排列并比较长度三子序列集，覆盖所有剩余可能。[三段枚举检查器](check_full_anchor.py)

唯一没有全双写字母的空类型是 $e=4,d=(0,1,3)$。三个字母在同一词对双写，记该对的秩为 $x$，剩下那个字母在另一对双写，记该坐标为 $y$。由 T2 的八格论证，各字母的全首、全末秩点恰占两格，四对占满立方体。由首到末，任一坐标非降，因为把较早的末匹配换为较晚位置便保留原链长度。前三个字母均从 $x=1$ 层走到 $x=2$ 层，两层各有四格，故第四个也必须从第一层走到第二层。两层的 $y$ 坐标和均为 6，四对匹配又逐对非降，故每一对的 $y$ 都不变。第四个字母在 $y$ 对应的词对双写，其 $y$ 必从 1 升至 2，矛盾。

二元 $(16,6)$ 保留长度 10，归一化后的额外词重量只能为 7、8、9。删除球实现遍历这三个重量层的全部 35,750 个顶点，把共享长度 10 输出的词对排除，得到 6,884,320 条向前边。四团搜索按递增顶点编号递归取公共邻居，候选数少于剩余团大小时终止，故覆盖每个四团一次。输出包含两常数加三条额外词的五词见证，保留位置枚举检查五个删除球两两不交。第二条路径以 NumPy 2.2.6、Numba 0.61.2 对全部词对重建 LCS 相容图。两个全图行摘要均为 `8d58e268c38aebc7d242c2596a2a3606f38079dee59dd5cb8a7a5cdd952e71ed`。[见证、无四团与删除球回执](binary/binary.json) · [位并行 LCS 输出](binary/lcs.log)

GitHub 返回的归档 SHA-256 分别为 cores 的 `04e27d0bc257bd9f8fbbf1b81dee3fcc4978f1fb39a7b803334f5cece60b4ed3` 和 binary 的 `e70fbe952c7dd323243fd517a13b0222f7cc366cb71dc4fb297b593478aeba62`。此目录保存了解包的原始文件。

在归档提交 [2df7e81](https://github.com/catavecljr/binary-deletion-codes/commit/2df7e81cb90e29e7d52e92f2c3ad6cd466a5f4eb) 上，轻量检查验证了两份托管回执中每个原始流的散列，按式 (1) 从长度 $2q$ 逐一向下试至首个可行长度，并复核五个全满字母的空类型，两个命令退出均为 0。[校验命令与摘要](cross-checks.json) · [阈值和达到阈值的向量](check_table.log) · [五个分段搜索结果](check_full_anchor.log)

对第六个空类型还可从三个空词逐次插入四个新字母，按其指定重数枚举所有插入位置，每层删去已共享某个长度三子序列的词组。投影到前一层只会减少公共子序列，故每个可行终态都有保留的父状态。[逐字母反向核查](check_three_pairs.py)。工作分支的最终托管入口逐字节对照九张重建向量表和二元见证回执，并重新运行上述轻量核查。

## 复跑

在仓库根目录运行。下面的抽查仅需 Python 标准库。整表由 T1 公式检查 $3\le q\le28$，其中 $26,27,28$ 覆盖统一周期起点 26 起的全部余数类。

```sh
python -B 07-EXTREMAL/verify_m2k3_threshold.py
python -B 07-EXTREMAL/results/issue10/check_table.py
python -B 07-EXTREMAL/results/issue10/check_full_anchor.py
python -B 07-EXTREMAL/results/issue10/check_three_pairs.py
```

完整重建在托管 runner 上运行，下方输出目录任选空目录。前一组需要 Python 标准库，后一组另需上文注明版本的 NumPy、Numba。

```sh
python -B 07-EXTREMAL/replay_issue10.py cores /tmp/issue10-cores
python -B 07-EXTREMAL/replay_issue10.py binary /tmp/issue10-binary
```
