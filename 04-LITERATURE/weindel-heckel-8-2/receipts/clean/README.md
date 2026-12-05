# 干净检出复跑回执

受检代码提交为 `bf096ef169e0be889f2c92df3afa0864a548c0ee`。核验在新的独立检出和新建的 Python 3.14.9 虚拟环境中执行。启动前工作树干净，`graph/source` 不存在。实际下载并验证 7 个上游 Git blob。以下命令中的 `python` 表示该虚拟环境的解释器，工作目录为复核目录。

| 命令 | 退出码 |
|---|---:|
| `python -m pip install --disable-pip-version-check --only-binary=:all: lmdb==3.0.0 numpy==2.4.4 ortools==9.15.6755 scipy==1.17.1 gurobipy==13.0.3` | 0 |
| `python -X utf8 replay.py --gurobi` | 0 |

[机器可读回执](receipt.json) 记录北京时间、命令、退出码、版本、实际输入与输出日志的 SHA-256。Gurobi CLI 捕获许可证规模错误后也会退出 0，实例状态见[原始 JSON](gurobi_results.json)。其余阶段分别见[穷举](01-exact.log)、[下载和逐边比对](02-graph.log)、[逐边整数模型](03-cpsat.log)、[等价装箱模型](04-highs.log)和[作者 LP](05-lp.log)。

日志合并标准输出与错误输出，用 UTF-8 和 LF 保存，本机目录以相对路径或占位符替换。[Gurobi 输出](06-gurobi.log) 另外移除了硬件型号与核心数、操作系统构建号、许可证到期日。回执保留该日志公开版及移除这些字段前的两个摘要。线程数、求解器版本、异常原文、数值和退出码保留。
