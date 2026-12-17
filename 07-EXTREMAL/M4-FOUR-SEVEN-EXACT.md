# 七字母四词的精确长度为 20

在七字母表上取四条等长词，限制每个字母在每行至多出现四次，六对最长公共子序列长度都至多四。则 $N_{4,4}(7)=20$。下界取[长 20 的四条原词](results/issue16-four-certificates/support3-more.jsonl)，按行计数并用普通前缀动态规划重算，六对 LCS 都是四。更长的反例可截取长 21 的前缀，故只需排除长 21。

## 频数表的覆盖

沿用[三行面拼接和小字母上界](M4-FOUR-MIDDLE.md)。删去一列后，六字母三行、四行界分别为 20、18，故每列至少两行非零，至少一行重数不小于三。每个三行投影都须满足秩格费用、各层容量、子字母表界及已证三行禁型限制。[枚举器](results/issue16-four-middle/lift_faces.cpp)按行递归分配总重数 21，仅在此前各行完全相同的列内要求非降，故只去掉列重标记。每个规范三行面都保存全部行置换。[拼接器](results/issue16-four-middle/join_fast.cpp)固定其中一个三行面，选取一对行作为共同投影，枚举投影相同的另一面。在公共行对重数相同的各块中枚举第四行的重排，第三行也相同的位置可排序。这样真实四词的表必然出现。再核对另外两个三行面、两字母投影中长五子序列不得共用、子字母表上界，按行置换与列排序取规范代表。

用上述入口重新生成[原普查](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47693050286/artifacts/16005956296)，逐行核对列数、重数和行长。原始文本 SHA-256 为 `f84a66101bcc9f51b1ddfbe1d947de772eeecdf77d77fecf26fcfd62f52503ee`。按四行都出现的字母数分层，保留原表的严格递增顺序，逐层比对字节散列。零至二枚均无表。

| 共有字母数 | 表数 | 禁型单射 | 原次序证明 | 本次补证 |
|---|---:|---:|---:|---:|
| [3](https://github.com/catavecljr/binary-deletion-codes/actions/runs/49116454224) | 2,161 | 1,052 | 1,109 | 0 |
| [4](https://github.com/catavecljr/binary-deletion-codes/actions/runs/49116454224) | 62,425 | 21,294 | 41,131 | 0 |
| [5](https://github.com/catavecljr/binary-deletion-codes/actions/runs/49118083273) | 662,462 | 145,489 | 516,973 | 0 |
| [6](https://github.com/catavecljr/binary-deletion-codes/actions/runs/49421154684) | 2,699,691 | 426,417 | 2,273,274 | 0 |
| [7](https://github.com/catavecljr/binary-deletion-codes/actions/runs/49421618810) | 3,395,845 | 379,412 | 3,006,720 | 9,713 |
| 合计 | 6,822,584 | 973,664 | 5,839,207 | 9,713 |

对每个禁型单射，核对[既有禁型及出处](results/issue16-seven-exact/cores17.json)、行映射和互异的目标列。删去多余出现只会缩短公共子序列，故被支配的禁型排除原表。余表使用[四行联合次序编码](results/issue16-four-small/profile_batch.py)。真实四词能选中自身表，在每行末尾按固定顺序补齐未激活副本，以终止于每个匹配点的最长链长给出高度，在每个二字母投影选择实际次序，故必给出模型。[编码的必要性](M4-FOUR-FIVE-EXACT.md)与字母数无关。

## 复核入口

[工作流](../.github/workflows/issue16-seven-exact.yml)和[检查程序](results/issue16-seven-exact/audit7.py)以[工件索引](results/issue16-seven-exact/catalog.json)固定四次原运行的提交、计划、各片摘要及证明包。每对数字与散列为工件 ID 和 ZIP SHA-256。shards 按零起分片号排列，每项先摘要、后原证明。六枚层的[原汇总](https://github.com/catavecljr/binary-deletion-codes/actions/runs/49299703398)因文件名前缀不符失败，128 份分片齐备，已单独重汇总。

三枚和四枚按此次序接成一份表，分组时从每层首个未被单射覆盖的编号重新开始。其他各层单独从零编号。按剩余原编号递增，三至五枚每组至多 96 张，六七枚至多 768 张。组号模分片数给出证明包位置。汇总 coverage.json 中 original 每项依次为组号、张数、片号、物理公式散列、DRAT 散列。对应目录为 group-组号。12,702 个旧判否组沿用原始求解和证明验证记录，本次核查分片摘要与覆盖，未全量重放旧 DRAT。

七枚共有的 3,928 组中，原判否 3,915 组，另 13 组未决。按 [catavecljr 的复验清单](https://github.com/catavecljr/binary-deletion-codes/issues/16#issuecomment-7767414749)，逐组按原 ids 顺序每 96 张切分，末批可短。按原组号、组内零起偏移比对[全部 102 份 DIMACS 散列](results/issue16-seven-exact/formula17.txt)，独立求解并用固定版本 drat-trim 验证。每批均要求求解退出 20、检查退出 0 且出现独立行 `s VERIFIED`。按清单行号模 12 查本次证明包，目录为 case-组号-偏移。工件受 Actions 保留期限制。
