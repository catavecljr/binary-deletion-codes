# 十四字母长 40、十一枚共有层的余表检验

[原枚举](https://github.com/catavecljr/binary-deletion-codes/actions/runs/50034492226)的 96 个分片共覆盖 19,083 种直方图。按原直方图号递增、同一直方图内按输出顺序，给 526,108 张表从零编号。[筛选工件](https://github.com/catavecljr/binary-deletion-codes/actions/runs/50059263850/artifacts/17117464813)的 origin.tsv 同时给出直方图内偏移、分片号和分片内行号，均从零计。tables.txt 第 i+1 行对应编号 i。

若七列在各行的重数和均至少为 21，可限制到这七列并分别截成 21 个符号，任意两行的 LCS 仍至多为 4。这与 [#34](https://github.com/catavecljr/binary-deletion-codes/pull/34) 的七字母上界 20 矛盾。该步依赖 #34 独立复核。cut.tsv 逐行给出原表号、七个从零计的列号和四个行和，覆盖 18,326 张。remaining.txt 逐行列出其余 507,782 个原表号。两种枚举的一致性和见证检查由上一级目录的 issue16-seven-cut 脚本验证。

只把余表按表文本字典序分组，每组至多 512 张，合计 992 组。组号模 128 分片。groups.json 和每组结果始终保存原表号，求解前和汇总时均核对余表清单。沿用四行联合词序公式，求解退出 20、验证退出 0 且有完整行 s VERIFIED 才整组判否。正例另验四行重数和六对 LCS。其他组保留原编号待查。
