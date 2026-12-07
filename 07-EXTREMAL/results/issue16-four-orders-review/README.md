# 两批词序证书的原件与重放

本目录从受检头 `265bd9622b3e387a2eb102350810d294826990e1` 的 40 个输入及 `f2e8439a475a69e04f03b36063c7e40dc3d28fe4` 的 72 个输入重新验证四行完整频数表与较小行、字母投影。早一批的 24 张二十五字母全表和后一批的 56 张全表分别都有独立的一般四词否定。其余的 32 个输入有 24 份否定、8 份实词。两批 112 项原始判决的 ZIP，以及用于复核来源及覆盖的其他 14 份工件，均按 GitHub 资产 ID、运行、完整头和 SHA-256 固定在 artifacts.json。[第一批原运行](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47764820399) · [第二批原运行](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47768659088)

工作流的 source 从固定原包重新生成输入和所有频数单射，验证两份计划与各自的原始计划逐项相等。四个 origins 分片分别运行旧双特殊列生成器、纯六恢复器及两个单特殊列恢复器。每个 proofs 分片重新编码七个实例，用原 SHA-256 比对 DIMACS，重验每个原 DRAT 或逐词检查实际重数及两套 LCS。最终 coverage 从通过的 16 个分片和四个来源重算每一次任意行、字母的单射。

综合工件名为 `orders-review-<实际受检头>`。下载解包后先核对本地 ZIP 的 SHA-256 与 GitHub 工件 digest，再从包根运行下列命令。最外层文件清单同时覆盖各分片证据与内部原始 ZIP 字节。

同一作业另上传轻量工件 `orders-review-summary-<实际受检头>`。其中的 SHA256SUMS 校验小包，full-package.SHA256SUMS 是大包全部成员的完整清单。小包同时含受检头、命令版本与数值退出、综合结果、112 项判决以及各来源 ZIP 指纹，可先以它登记抽查。

```bash
sha256sum --quiet -c SHA256SUMS
cat head.txt combine.exit.txt orders-review-results.json
```

应看到受检提交全长 40 位、综合入口退出 0、两批分别为 39 项否定与 1 项肯定、65 项否定与 7 项肯定；合计 104 个 20/0 和 8 个 10。checked-decisions.json 的 112 条记录给出原输入、原来源、未压缩 CNF 指纹、否定的证明指纹或肯定的实际词。replays 内各分片的 originals 目录保留原始 ZIP；同层的逐例目录保留本次 DRAT 验证实际命令、数值退出码和原始 stdout/stderr。source 内保存两个原始计划、覆盖明细、抽查用完整频数表、辅助历史 ZIP 和最终余表。origins 内保存四个完整性枚举的原始输出。

在仓库检出根目录上，可用标准 Python 构建输入并重算一个分片。准备固定版本的 drat-trim 可使用本仓库 issue16-three/round.sh 的 solver 作业。缓存沿用 `<cache>/<受检头>/<原工件名>.zip`；缓存缺包时使用已认证的 GitHub CLI 下载并验证。

```bash
mkdir -p prep evidence
python -B 07-EXTREMAL/results/issue16-four-orders-review/review.py --cache archives --out prep source
python -B 07-EXTREMAL/results/issue16-four-orders-review/review.py --cache archives --prep prep --out evidence replay 0 --parts 16 --bin solver/bin --originals
```

纯六另有一份先前的十五字母四词证明。origins/pure 重新从已固定 SHA-256 的历史 ZIP 取出原 CNF、DRAT 并执行检查，所得 48 个完整频数轨道分别具有该子谱的行及字母单射。这一项与本目录的 112 份输入单独计数。
