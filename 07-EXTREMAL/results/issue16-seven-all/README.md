# 七字母长 21 全共有层

[原普查](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47693050286/artifacts/16005956296)有 6,822,584 张表。仅提取七列都为正的 3,395,845 张，保持相对次序，按零起重新编号。此前三至五枚共有见[前层说明](../issue16-seven-six/README.md)。六枚共有的[原计算](https://github.com/catavecljr/binary-deletion-codes/actions/runs/49299703398)全部 128 片通过，仅汇总时沿用了错误的工件前缀。[修复后的独立汇总](https://github.com/catavecljr/binary-deletion-codes/actions/runs/49421154684/artifacts/16823882133)校验原计划和 128 份摘要，ZIP 的 SHA-256 为 f8f87a58a850a5ef51d57c1ee7a64ec21b5938314546f20dc7e8db8d07cb3948。六枚共有层 426,417 张有禁谱单射，2,273,274 张由 2,960 组次序证明排除。余零。

本批逐项检查禁谱投影，余表每组至多 768 张，按组号模 128 分片。求解和证书均通过才排除该组。其他情形保留组号和表号，若有解则核对实际词、六对 LCS 和重数。最终按本头完整工件名核对分片与排除集。未独立验收。
