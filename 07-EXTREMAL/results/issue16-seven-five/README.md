# 七字母四词的共有字母分层

[原频数普查](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47693050286/artifacts/16005956296) 的长 21 原表共有 6,822,584 个轨道。按四行共有字母数从零到七依次有 0、0、0、2,161、62,425、662,462、2,699,691、3,395,845 张。每行每字母至多四次，每对最长公共子序列长度至多四。

[前轮](https://github.com/catavecljr/binary-deletion-codes/actions/runs/49116454224) 的 [计划](https://github.com/catavecljr/binary-deletion-codes/actions/runs/49116454224/artifacts/16677440708) 和 [汇总](https://github.com/catavecljr/binary-deletion-codes/actions/runs/49116454224/artifacts/16677611431) ZIP SHA-256 依次为 c58b20d71ed912341bc0e8ddbea2e700ef3f6adba31fd62a78542a40e86d4354、a17d87c104ab93edd23cdd5078bfc0b5c99f3f3d1d3ca736ffcd041be3934486。恰三枚时，1,052 张含禁谱，剩余 1,109 张经 12 组联合次序公式排除。恰四枚时对应为 21,294 张与 41,131 张，后者经 429 组排除。禁谱单射把禁谱每个字母分配给不同的原列，逐行重数不超过原列，故任何原词会给出已排除的投影。组内真实词必给共享次序公式一个模型。每组求解退出 20、DRAT 检查退出 0 并有 s VERIFIED。长 20 的四条词没有四行共有字母且六对 LCS 均为四。截短不增加共有字母数，故四行共有字母至多零至四枚各情形的精确长度均为 20。待独立复核。

本轮只对原表中恰五枚的轨道按原顺序重新编号。先做单射和逐项核对，再将其余原表每 96 张分一组，分配到 160 片。预算用尽时未开始的组用 UNSTARTED 标记，和 UNKNOWN 一起保留在 unexcluded 中。可满足时逐项复核真实词。恰六枚和七枚不在本轮范围内。
