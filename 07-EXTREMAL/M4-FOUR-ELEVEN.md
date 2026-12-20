# 十四字母四词长 40，恰十一枚共有的排除

四条词各长 40，字母表大小为 14，每行每字母至多四次，六对最长公共子序列均至多四。若恰有十一枚字母在四行均出现，则这样的四词不存在。本记录只处理这一层。一般长 40 仍开放。

## 从重数到词序

沿用[逐列费用界](M4-FOUR-REMAINING.md)及[三行投影条件](M4-FOUR-MIDDLE.md)。先去掉每列的行标。四行合计 160 项，枚举十四个非降四元组的重集，恰十一列最小值正。high_ceiling.py 对非负剩余费用作剪枝，零费用尾部按剩余列数、质量、共有数枚举。共 19,083 种直方图。

定向程序 tight.cpp 固定三个 4 的列。其较小项所在行必须互异，否则同一三行面有两列 444，违反满列限制。按缺项大小固定这些行，等值时允许交换。对有 444 的面，其余含两个 4 且第三项为 2 或 3 的投影，较小项必须落在同一行，否则支配三词禁型 244 424 444。枚举该行的所有选择，在保持已固定缺项的行置换下取代表。其余列遍历不同排列，相同类型只取非降次序。

对每个后缀、每行剩余长度及相应三行面的各项费用分别取最低值。给定该行的数字后，其余三项的无向类型已定。独立取最低值放宽了后缀的共同取法，最低费用超额才排除。另核对二列相容、旧三词禁型、行长和小子集投影界。叶节点在 24 个行置换下取列排序后的最小代表。每个代表的无向直方图唯一。

按直方图零起编号模 96 分片，原编号按直方图号递增、同一直方图内按输出次序排列。共 526,108 张表。任意七列若四个行和都至少 21，则限制到这些字母再各截至 21，重数和两两 LCS 上限保持，与[七字母上界](M4-FOUR-SEVEN-EXACT.md)矛盾。共有 18,326 张具备这样的见证。

余下 507,782 张按表文本字典序，每组至多 512 张，共 992 组。沿用 [profile_batch.py](results/issue16-four-small/profile_batch.py) 的四行词序析取公式。951 组覆盖 486,790 张。其余 41 组中，40 组原求解退出 20，复验使用散列相同的公式和证明。第 375 组按原偏移每 64 张重建，共 8 批。续验 48 条记录覆盖 20,992 张。求解退出 20、证明检查退出 0 且有独立行 `s VERIFIED` 才计入判否。首轮检查退出 0 却缺验证行的组均由续验接替。

## 复核入口

[索引](results/issue16-eleven-review/sources.json)按阶段固定完整提交、运行号和每个工件的编号及 ZIP SHA-256。orders 的 raw 编号为组号模 128，retry 的 raw 编号为原组号。第 375 组在包内查 split-0 到 split-448，其他续验组在首轮包内查公式与证明，续验包内查加时验证日志。

|阶段|运行|汇总或原表|
|---|---|---|
|定向|[50034492226](https://github.com/catavecljr/binary-deletion-codes/actions/runs/50034492226)|[17109063570](https://github.com/catavecljr/binary-deletion-codes/actions/runs/50034492226/artifacts/17109063570)|
|七列|[50059263850](https://github.com/catavecljr/binary-deletion-codes/actions/runs/50059263850)|[17117464813](https://github.com/catavecljr/binary-deletion-codes/actions/runs/50059263850/artifacts/17117464813)|
|词序|[50060057038](https://github.com/catavecljr/binary-deletion-codes/actions/runs/50060057038)|[17204577320](https://github.com/catavecljr/binary-deletion-codes/actions/runs/50060057038/artifacts/17204577320)|
|续验|[50348164690](https://github.com/catavecljr/binary-deletion-codes/actions/runs/50348164690)|[17257907220](https://github.com/catavecljr/binary-deletion-codes/actions/runs/50348164690/artifacts/17257907220)|

从仓库根目录在有 Actions 读取权限的托管环境运行 `bash 07-EXTREMAL/results/issue16-eleven-review/review.sh`。同头审计重建全部直方图、抽重生第 0 片，校验 96 个原包、重排原表、双算法筛选、逐张回查见证并核对两轮 169 份分片摘要与编号。全量重生时将 review.sh 中 sample 命令的分片号 0 依次换为 0 至 95，比对各自的原输出散列。审计复用受检运行的证明验证记录，不全量重放 DRAT。工件下载依赖 GitHub 保留期。
