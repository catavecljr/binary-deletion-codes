# Weindel–Heckel 表 2 的 (8,2) 复核

**精确最优值为 7。** [中文报告](复核报告.md) · [穷举与七码字见证](exact/result.json) · [图编号与逐边比较](graph/README.md) · [求解器回执](solver/README.md) · [发表版本与溯源](sources/README.md)

### 复跑

[干净检出的实跑回执](receipts/clean/README.md)包含从空缓存下载上游文件后的完整命令、输入摘要、逐阶段输出和返回码。

在本目录运行。只验证精确最优值可用 `python exact/verify.py`，该脚本只依赖 Python 标准库。完整复跑使用 Python 3.14.9。在独立 Python 环境中执行：

```sh
python -m pip install -r requirements.txt
python -X utf8 replay.py
```

首次完整运行会通过 HTTPS 从固定提交下载 7 个上游文件，在使用前逐个校验 Git blob。后续可用已校验的本地缓存。程序写出本次的 `run/receipt.json` 和逐阶段输出，包括实际参数、数字退出码、版本、输入 SHA-256 和日志 SHA-256。要一并实跑作者 Gurobi CLI，可在同一环境安装 `gurobipy==13.0.3`，执行 `python -X utf8 replay.py --gurobi`。需同时查看 `gurobi_run` 和求解状态，受限许可证会在进程退出 0 时留下错误记录。

### 公开材料的范围

本目录包含本次自有报告、标准库穷举、独立边表、核对脚本、命令与计算回执。上游仓库固定在 `885945f7f6747fca0e887d74fe1cde5ac23543b7`，原数据及源码从 [作者仓库](https://github.com/MLI-lab/DistributedFunSearch/tree/885945f7f6747fca0e887d74fe1cde5ac23543b7) 获取。论文和论坛记录以 [固定来源、页码及摘要](sources/README.md) 引用。公开日志使用相对路径或占位符替换本机目录，保留求解状态、错误原因、命令参数、编号和数字结果。

本地原始归档提交为 `cd14633bf7a123f810cb94a23865c01263adc294`，原 ZIP 的 SHA-256 为 `af566336e57d3fa8e2ab48023d84b39a1f4f2fa3e4bc97207c137618dfb306d7`。发布前已核对 ZIP 校验、提交标识及包内全部 95 个文件的字节。该摘要标识本地原件，公开分支包含经过筛选的材料。
