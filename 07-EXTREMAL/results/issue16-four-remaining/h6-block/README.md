# 六个同向高列的三词编码

对一般四词重数谱

```text
1144 1144 1144 1144 1144 1144 4420 4420 4430 4430 4440
```

`block.py` 只枚举前三词的出现次序。第四词直接还原。该谱是 25 字母、行长 65、六个高列完全同向分支的必要投影。若有四词模型，它证明此投影可行；若有经独立验证的不可满足证明，它排除整个分支。另一目录 `h6-next-review` 保存该必要性的逐个单射。

## 等价归约

用 $A,B,C,D$ 依次记四词，$H$ 是前六个字母，$P$ 是其余五个字母。$A,B$ 在每个 $H$ 字母上只出现一次，$C,D$ 各出现四次。$D$ 只含 $H$。

任取 $x,y\in H$ 及 $1\le k\le4$。若 $x$ 的第 $k$ 份分别在 $C,D$ 中先于 $y$ 的第 $k$ 份，则两词都有 $x^k y^{5-k}$。因此，$H$ 各字母第 $k$ 份出现的线性次序在 $C,D$ 中互为逆序。

固定 $k$，例如 $k=1$。在 $C$ 内保留全部 $P$ 的出现以及每个 $x\in H$ 的第 $k$ 份，把其余 $H$ 出现删去，得到 $S$。$S$ 是原 $C$ 的子词，每个保留的 $H$ 标记与每份私字母的先后均沿用原位置。若将 $S$ 的各个 $H$ 标记在原位复制四次而得到 $C'$，则 $\operatorname{LCS}(A,C')=\operatorname{LCS}(A,S)$，对 $B$ 也同理。任何共同子序列对每个 $H$ 字母只用一次，可以把选中的那一份映回唯一的原标记。私字母完全保留，其相对次序与相对该标记的位置均保持。另一个方向由 $S$ 是 $C'$ 的子词得到。

在 $D$ 中同样按该层次序把六个字母写成四重块，可得 $D'$。$A,D'$ 与 $B,D'$ 的 LCS 只取决于 $A,B$ 的 $H$ 子排列与 $D$ 第 $k$ 层的诸字母次序。各高字母仍至多匹配一次，选中层次序是原 $D$ 的子词，所以两对均满足上界。$C',D'$ 只共享 $H$，且六块次序相反，故 LCS 恰为四。于是从任意原四词见证都能得到这样的四词块模型。

六个 $H$ 重数列完全相同，可以按 $S$ 中的先后统一重标成 0、1、2、3、4、5。反过来，若有 $A,B,S$ 满足三对 LCS 至多四，$S$ 中六个标记按上述次序，而 $A,B$ 各自的 $H$ 子排列没有长度五的严格降序子序列，就取

$$C'=\operatorname{expand}_H(S), \qquad D'=5^4\,4^4\,3^4\,2^4\,1^4\,0^4.$$

此时另外三对 LCS 也至多四，重数和原谱逐项相同。由正反两向，这一编码覆盖全部原四词模型的存在性。

## 公式

三词重数转为 `111 111 111 111 111 111 442 442 443 443 444`，行长 26、26、20。复用仓库 `issue16-three/endpoint_cnf.py` 的出现全序和 `formula.py` 的严格匹配链高度，分别约束 $AB,AS,BS$。每对字母的二元投影采用完整交织表。所有进入第四词的比较都可显式写出。对每个五元 $H$ 子集，将其标号按降序写成 $x_1,\ldots,x_5$，在 $A$、$B$ 各置一条子句，禁止四个相邻比较 $x_i<x_{i+1}$ 同时为真。两行总计十二条这样的子句。

对两个 $P$ 字母，$A,B$ 各拥有四份，同层次序在二者中相反，显式加入这一已由 LCS 界蕴含的约束。两个等型私列可以按在 $A$ 中首份出现的先后重标。六个高列由 $S$ 统一编号。

主 DIMACS 含 **3182 个变量、55216 条子句**。仓库当前基元生成的未压缩 SHA-256 为 `edcef5573bc47fa1b4bdce016bc8c4962c781f31a727385d076fdb8ff438bfe4`。

## 托管命令与原始收据

在受检仓库根目录运行，将 `BLOCK` 设为本文件同目录下的 `block.py`，`BIN` 指向包含 `cadical`、`drat-trim` 的目录。`OUT` 是本次工作的全新输出目录。传入 `git rev-parse HEAD` 的实际提交；脚本会将该命令及数值退出码、原始输出一并留存。

```bash
python -B "$BLOCK" --repo . selftest
python -B "$BLOCK" --repo . solve --bin "$BIN" --out "$OUT" --head "$TESTED_HEAD" --seconds 900 --proof-seconds 900
python -B "$BLOCK" --repo . audit --out "$OUT" --head "$TESTED_HEAD" --bin "$BIN" --proof-seconds 900
```

单独生成或解码可运行 `encode instance.cnf` 或 `decode solver.stdout`。`solve` 保存 `head.txt`、`provenance.json`、`result.json`、`instance.cnf.gz` 和各命令的 `.command.json`、`.exit.txt`、`.stdout`、`.stderr`。不可满足时还保存 `solver.drat.gz` 与原始验证器记录。只有求解 20、验证器 0、其原始输出含 `s VERIFIED`，程序才写 `UNSAT`。求解 10 时必须从实际模型解码，核对四行的逐字母重数和六个普通前缀动态规划 LCS 才写 `SAT`。未知结果保留收据，入口返回 2。

`audit` 对照受检头，重新生成相同 DIMACS，重算原包中实例和证明的未压缩哈希。传入 `--bin` 时，对 UNSAT 再从压缩的原始证明重跑 `drat-trim`；对 SAT 则重新读取求解器模型，独立恢复四词并重算 LCS。

正控 `sat-control` 从提交 `35314b7d63756d511b43cad144898d3b55407ddb` 的十一字母三词实词删去两个高字母获得，可以直接接上反序第四词。`selftest` 为这个正控的全部 2837 个 CNF 变量构造完整赋值，逐条验证 49199 条 DIMACS 子句，再走正式模型读取与四词解码入口，所得六对 LCS 均为四。负控 `unsat-control` 含两个在前三行皆满四的私字母，仅靠这两个字母已不可实现。两个控制可用相同托管入口分别运行：

```bash
python -B "$BLOCK" --repo . --case sat-control solve --bin "$BIN" --out "$OUT_SAT" --head "$TESTED_HEAD"
python -B "$BLOCK" --repo . --case unsat-control solve --bin "$BIN" --out "$OUT_UNSAT" --head "$TESTED_HEAD"
```
