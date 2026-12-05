# 求解复跑

在 `04-LITERATURE/weindel-heckel-8-2` 目录执行以下命令。先运行本复核的独立枚举与图核对，生成 `exact/edges.tsv`、`graph/verified.graph` 和 `graph/graph_d_s2_n8_q2.mapping`，并由 `graph` 下载固定提交的作者源码。原始输入归属及散列见 [graph](../graph/)。

本次使用 Python 3.14.9、OR-Tools 9.15.6755、SciPy 1.17.1、NumPy 2.4.4。SciPy 随附 HiGHS 1.12.0。可在独立 Python 环境安装以下依赖。

```sh
python -m pip install ortools==9.15.6755 scipy==1.17.1 numpy==2.4.4
python solver/crosscheck_cpsat.py
python solver/crosscheck_highs.py
python graph/source/analysis/baselines/upper_bounds/upper_bound_LP.py --n 8 --s 2 --q 2 --solver scipy --json
```

两个开源求解入口验证作者 `gurobi_mis.py` 源文件的 SHA-256，再调用其原版无权 METIS 读取函数。程序逐项核实 256 个码字与 METIS 编号的映射、17,183 条边、邻接对称性及与独立边集的一致性。

- CP-SAT 为每个顶点创建二元变量，每条冲突边加一个 `x[u]+x[v] <= 1`，目标最大化变量和。本次使用单线程且未提供初始解，返回 OPTIMAL、目标值 7 和最佳上界 7。返回的七码字解也通过作者的邻接验证。[CP-SAT 回执](receipts/cpsat.json)
- HiGHS 对 64 种长度 6 的输出各建立一条约束，要求具有该输出的码字最多选取一个。脚本检验 64 行诱导的冲突边与作者解析器的每条边完全一致。对于二元变量，该装箱模型与逐边模型有相同的整数可行解。HiGHS 最优上下界均为 7.000000000000022、gap 为零，七个实际选中顶点通过邻接验证。[HiGHS 回执](receipts/highs.json)
- 作者的 LP 脚本给出分数上界 8.251851851851853，字段 `lp_bound_floor` 为 8。这条输出解释 LP 栏的取整值。[LP 原始输出](receipts/upstream_lp.json)

## 作者 Gurobi CLI

安装版本为 `gurobipy==13.0.3`。以下命令调用作者原脚本。需能覆盖本模型规模的 Gurobi 许可证才能完成优化。

```sh
python -m pip install gurobipy==13.0.3
python graph/source/analysis/baselines/lower_bounds/gurobi_mis.py --metis-file graph/verified.graph --threads 1 --timeout 30 --mip-gap 0 --output solver/generated/gurobi_results --log-dir solver/generated/gurobi_logs
```

脚本读取一行 1-based 邻居后减 1，仅对较大的邻居编号加入边约束。有可行解时，它以 `int(ObjVal)` 为下界，读 `ObjBound` 为上界，读 `MIPGap` 为 gap，将变量值大于 0.5 的顶点写作 0-based 解。此次模型成功构造，受限许可证在 `model.optimize()` 阶段返回 `Model too large for size-limited license`。作者脚本捕获异常、写入 `runs[0].error` 并退出 0。该次运行没有上下界和码本。[Gurobi 原始 JSON](receipts/gurobi_results.json)

四项复跑的实际参数和数字退出码见[命令回执](receipts/commands.json)。CP-SAT 和 HiGHS 回执逐字提取本次标准输出末尾的 JSON。Gurobi 与 LP 回执是各自原脚本生成的 JSON。METIS 文件摘要对应实跑文件的换行编码，跨平台比对边集请使用规范 TSV 摘要。
