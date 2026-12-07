# 135 词的临界长度与最早统一起点

设每个字母在每个词中至多出现四次，任意两个不同词的最长公共子序列至多为四。对于 135 个等长词，

$$N_{4,135}(2807050)=213868,\qquad N_{4,135}(2807051)=213869,\qquad Q_*(135)=2807051.$$

这里 $Q_*$ 为从该字母数起及之后每个字母数都达到通常上界的最小起点。所用一般上界和较大一侧之后的充分性见[投影价格](M4-PROJECTED-PRICE.md)及[统一构造](M4-UNIFORM-PARITY.md)。

写 $C=\binom{135}{3}=400995$、$D=\binom{134}{2}=8911$、$\mu=24D=213864$。一般上界为 $\mu+\lfloor 8s/135\rfloor$，其中字母数 $q=7C+s$。在 $s=85,86$ 时上界都为 213869；已入库的充分线从 $s=86$ 起对每个后续整数都取到一般上界。

较小一侧取普通七字母三点方格，按模 135 的三元组平移轨道指派短点。45 张特殊面构成一个轨道，三点依次相差 45，每张给一个不同低点。其余 $400995-45$ 个三元组分成 2970 个满轨道，每个点各短 2970 次。45 个低点再各短一次，行长 $28D-12(2971)=213856$；另 90 行已长 213868。在低点放 45 圈边和 23 条覆盖边，每端每次补四位，只有第零点多四位。补边后截齐，在该行将 17 个仍有重复出现的字母各分出一个新标签，即实际用齐 $7C+68+17=2807050$ 个标签。每一对行的三元组段用导数键反序拼接，同端点对的边在首尾反序，分裂标签只会减弱公共子序列。较大一侧用统一构造的删角、拆分和补边，用齐 $2807051$ 个标签，达到 213869。两份实际词分别独立核验了全部 9,045 对 LCS，每一对都等于四。[小侧完整词](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47766661133/artifacts/16036008311) · [大侧完整词](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47766661133/artifacts/16036217487)

小侧达到 213869 要求 $\Delta=0,L=5$。从四点高列的必要条件，按亏面枚举的 41 个抽象图只有 125 个有向实际几何。价筛排去 118 个；余下七个的共同高列、发生顺序、末端秩以及每行费用上限进入同一个公式。每个候选的私列仅在其面上出现，因此允许独立的面内选谱。每个真实词族在每个共同字母上读取同一组末端秩矩阵，在每行读取实际首次次序；同频列可按首个共有行的首次次序作一致重名。将每个有四重强强的标记的实际公共格填入公式，逐格唯一、每行费用至多三，故存在实际词就必有模型。此必要性无需任何正面端秩额外分类。[亏面图及单面价格原件](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47765273996/artifacts/16035697384) · [联合秩再生及证书](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47768205924)

各行四分费用上限为三，七个必要模型均为不可满足。逐项的原始公式和 DRAT、求解和校验命令以及实际 SHA 见[七例原件与两个实词文件的清单](results/issue16-loss-five/originals.json)。第 93 例原求解器返回 20，首次检查打印 `s TIMEOUT`。该例物理公式为 68595 个变量、882901 个子句。延长时间后，固定检查器在同一份 1305387367 字节的 DRAT 上返回 0 并打印 `s VERIFIED`。[第 93 例原件重放](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47773805284/artifacts/16041560044)

这排除了较小一侧的唯一更长候选。较大一侧的构造达到一般上界，已证充分线覆盖其后所有整数。较小一侧未达到通常上界，故统一起点恰为 2807051。这里解决的是 $k=135$ 的这两个长度和统一起点。

## 复现

从仓库根目录运行。每个任务使用单独的空输出目录或独立检出。依赖 Python 3.11 或以上、Node、C++、zstd 和 GitHub CLI。词文件格式及独立检查器同 [81 词端点](M4-K81-EXACT.md)。

```bash
export GITHUB_SHA=$(git rev-parse HEAD)
d=07-EXTREMAL/results/issue16-loss-five
bash "$d/audit.sh" geometry
bash "$d/audit.sh" 85
bash "$d/audit.sh" 86
```

分别检出 `marijnheule/drat-trim` 的 `2e3b2dc0ecf938addbd779d42877b6ed69d9a985` 到 `checker-source`，在七个独立目录中运行 `bash "$d/audit.sh" proof 编号`。程序先重建 DIMACS，核验原始 ZIP 及成员，再对物理公式逐字节比较，最后重放原始证明并验证状态行。归档期满时可用保留的原始 ZIP 运行 `original.py`。也可用本目录 `joint.sh joint 编号` 的编码及 CaDiCaL 命令重新生成证明，然后在生成的物理公式上运行固定的 drat-trim 并核查 `s VERIFIED`。各任务、依赖和完整归并入口见[托管工作流](../.github/workflows/issue16-critical135-audit.yml)。[亏面分类与完备枚举](results/issue16-loss-five/README.md)
