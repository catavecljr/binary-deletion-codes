# 四词有限参数的证书重放

`originals.json` 列出 113 个 GitHub 原始 ZIP。每项保存受检提交、运行号、工件 ID、字节数及 SHA-256。首次运行由 GitHub CLI 下载，已有同哈希文件时可复用。程序检查 ZIP 内的 `head.txt`。

|输入|本轮的核查|
|---|---|
|一般词序的 38 个实例|从重数表重建 DIMACS 并对照原 SHA-256。原判 20 的逐份重放 DRAT；原判 10 的逐行检查重数、逐对重算 LCS。|
|21 字母长 57 的 17 个频数实例|从固定五列重建 DIMACS，将经验证的否定与整数树按同一完整代表取并集。|
|三个端点的 48 份整数树分片|重建初始面、项目的 185 个禁谱和所有第四坐标；仅用整数检验每个关闭叶，再列出尚有开放叶的代表。|
|两份各 32 片的四高普查|核对 Burnside 轨道总数、整表哈希、原探针和新探针的具体行与字母单射。三条四字母新核另以独立的回溯匹配器计算交并。|
|25 字母长 65 的六高分支|重建总频八私列、单个 1234、同向高列及双特殊列的图、配平、亏额、完整谱与单射。六个同向 1144 的公共十一字母子谱使用一般模型和等价的块序模型分别求解。|
|四份实词构造|重建 q=14、15、18、19 的代码，核对全部十六条词，与归档逐字节对照。常规动态规划和位并行算法各验算 24 对 LCS。|

在研究仓库根目录运行。每项工作从 `git rev-parse HEAD` 记录真实提交；托管工件中的 `*.command.txt` 或 `*.command.json` 保存实际参数，`*.exit.txt` 保存十进制退出码。

```sh
d=07-EXTREMAL/results/issue16-four-ledger
export GITHUB_SHA=$(git rev-parse HEAD)
bash "$d/round.sh" source
```

词序或频数分片的命令为 `bash "$d/round.sh" replay order 0` 或 `bash "$d/round.sh" replay anchor 0`。准备置于 `solver/` 的程序由既有 `issue16-three/round.sh solver` 生成。`trees 0` 从 `priors/` 读本轮 source 工件；`query 0` 与 `block` 执行新探针。各工作目录和下载命令见 [工作流](../../../.github/workflows/issue16-four-ledger.yml)。

最终工件 `finite-conclusions` 含逐项结果、字母和行单射、尚待处理的完整重数表以及两份独立匹配器的输出。`finite-probe` 和 `finite-block` 保存新鲜的原始 CNF、证明或词列、求解日志；`finite-replay` 保存历史证明的复跑日志，原证明通过清单中的 SHA-256 定位。`UNKNOWN` 和 `RELAXATION_SAT` 在未决范围中保留。
