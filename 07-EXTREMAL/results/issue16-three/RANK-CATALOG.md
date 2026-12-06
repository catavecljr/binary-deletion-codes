# 按近取等预算列举四重数秩像

设字母的三张合法秩矩阵为 $A_{ij},B_{ik},C_{jk}$。对固定 $A,B$，逐值对定义

$$S_{xy}=\{(j,k):\exists i,\ A_{ij}=x,\ B_{ik}=y\}.$$

若 $S_{xy}$ 有一条两个坐标同时严格增加的长 $d$ 链，则 $C$ 在链上至少取 $d$ 种值。不同 $(x,y)$ 属于三维秩像中不同的纤维，故秩像大小至少为 $\sum_{x,y}h(S_{xy})$，其中 $h$ 是严格链的最大长度。每个 $S$ 至多十六格。取 $S$ 中行优先次序最先的 $p$，则 $h(S)=\max(h(S\setminus\{p\}),1+h(S\cap\operatorname{SE}(p)))$；这里 $\operatorname{SE}(p)$ 要求两个坐标均严格增大。该递推按位掩码数值递增顺序预填全表。

程序枚举全部 $A,B$。仅当上述下界大于上限时略过该对。余下每一合法 $C$ 按四个取值把 $(j,k)$ 方格分成四层；各层取 $(A_{ij},B_{ik})$ 的集合并即得实际秩像。每个不同的合格掩码保留一份实际矩阵，输出时再用三重循环直接重建掩码。**不做矩阵对称轨道约简。** 为降低矩阵对数，内部把非增重数顺序反转，在输出时逐张转置并恢复原来的三条秩坐标。

给定一个重数谱，各列已证局部下界为 $L_a$，余量 $s=64-\sum_a L_a$。任何不交打包中，每一列都至多占 $L_a+s$ 格。因此按 $L_a+1$ 制成的目录覆盖所有零松和一松谱。合格的 $L_a+1$ 格若真包含目录中的 $L_a$ 格，打包时可以使用后者替代。查找时把各列旋转到真实的行序。分支可选候选数最少的字母，或可被较少候选覆盖的秩格；后一情形须枚举该格由哪个字母的哪个候选覆盖，并在剩余余量为正时另枚举该格留空的分支。超预算输出 UNKNOWN。松弛超出配置范围输出 SKIPPED。打包 SAT 时给出三矩阵及真实掩码，仍需检验实际词序。打包 UNSAT 可以排除该重数谱。

```sh
g++ -std=c++17 -O3 -Wall -Wextra -pedantic rank_catalog.cpp -o /tmp/rank_catalog
python -B check_catalog.py --generator /tmp/rank_catalog
mkdir -p catalogs
for t in 441 442 443 444 433 432 431 422; do
  /tmp/rank_catalog "$t" 1 "catalogs/$t.tsv" || exit 1
done
python -B pack_catalog.py --catalog-dir catalogs --profiles q9-cores.txt --out q9-pack.jsonl --slack-max 1 --nodes 250000
```

大型目录可按第一张矩阵序号切分，例如 `rank_catalog 444 1 catalogs/444-0.tsv 0 8`，共需八片。每片写一份排序的 TSV 及同名附加 `.json` 的回执，回执含实际矩阵数、检查过的矩阵对数、被链高排除的对数、进入枚举的第三矩阵总计、每种基数的三元组数和不同掩码数。打包器要求选用的同型同预算分片齐全，消去不同分片之间重复掩码，并验证每个矩阵见证。传入 `--rank-reference` 指向前期托管的 `ranks-TYPE.stdout` 所在目录，可对已核型用早先全枚举结果交叉核对原始三元组数、最小值及极小三元组数。完整性与真实词结论应分别审阅。
