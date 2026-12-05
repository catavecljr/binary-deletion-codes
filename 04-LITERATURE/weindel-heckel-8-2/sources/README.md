# 表中 8 的来源记录

复核对象是 Franziska Weindel 与 Reinhard Heckel 的 *LLM-Guided Search for Deletion-Correcting Codes*，二元、码长 8、删除 2 位。检索截至 2026-12-05。论文使用符号 `s` 表示可删除的位数。

| 版本 | 核查位置 | 读到的内容 |
|---|---|---|
| [arXiv v1](https://arxiv.org/pdf/2504.00613v1#page=37) | 第 37 页，表 4，`(8,2)` 行 | 最佳已知值 7。 |
| [较早 ICLR 2026 稿](https://openreview.net/pdf/3acf53c56d6bed9d1199787af5b72aba15d764e4.pdf#page=31) | 附录 I，第 31 页，表 4，`(8,2)` 行 | 最佳已知值 7。该表未列 ILP 栏。 |
| [匿名 TMLR 送审稿](https://openreview.net/pdf/fc33f565559c14809d73e3d34147e9c1038dcfdc.pdf#page=9) | 第 9 页，表 2，双删除组，`n=8` 列 | LP 上界 8，ILP 上下界均为 8，OnlineMIS 和 ReduMIS 均为 7。两个 ILP 数字至少可定位到这一版本。 |
| [arXiv v2 原始 TeX](https://arxiv.org/src/2504.00613v2) | `main.tex` 第 575、577 行分别为列标题与双删除组标题，第 579、581、583 行分别为 LP 上界、ILP 上界、ILP 下界 | 三个 8 均为表格正文中的字面值。源码包未给出生成该单元格的求解器回执。 |
| [TMLR 发表版](https://openreview.net/pdf/3877b05d22c2dc202b1750b4a1ecf7b3aaafbf50.pdf#page=8) | 2026 年 6 月，第 4 页 §3、第 8 页表 2、第 26 页附录 G 表 6 | §3 用共享长度至少为 `n−s` 的子序列定义冲突。表 2 的双删除组在 `n=8` 列仍列 ILP 上下界 8/8。表 6 列 256 个顶点、17,183 条边。 |

OpenReview 固定 PDF 的表格从索引正文按行列核对。对三个固定 PDF 的本地直连均返回 HTTP 403，故未取得其文件字节或计算本地校验值。表中固定 OpenReview URL 的末段是文献定位标识。arXiv 的以下 SHA-256 是实际下载字节的摘要。

| 取得的文件 | SHA-256 |
|---|---|
| arXiv v1 PDF | `7cd4cde781495f513b63b7343270fda3aab8d4fb5e21e2fd03b3603082c72c88` |
| arXiv v2 PDF | `6b8b1ee6088cc03ec95d5aafeedd3f3866e0e33f7678e8a675611b054b7a32ab` |
| arXiv v2 TeX 源码包 | `cc1e013548d068dacca10fe4bc4d1834180707fd01fa5e067f04e9146db3150c` |

## 作者仓库与论坛记录

- 固定代码提交为 [885945f7f6747fca0e887d74fe1cde5ac23543b7](https://github.com/MLI-lab/DistributedFunSearch/tree/885945f7f6747fca0e887d74fe1cde5ac23543b7)。`analysis/utils/best_known.py` 第 39、119 行把这组参数的参考目标列为 7。[训练参考值](https://github.com/MLI-lab/DistributedFunSearch/blob/885945f7f6747fca0e887d74fe1cde5ac23543b7/analysis/utils/best_known.py#L39)
- 公开 LMDB 的 `data.mdb` 对应 Git blob `5b2c1bc1628351e6d5c5df5f9b356fee2806cf0b`。同一 blob 可追到 2025 年 3 月的旧路径。后来的集群脚本从挂载的图目录读入 METIS 并把结果写入作业目录。脚本的存在不能确定写表时使用的输入字节。[原始图提交](https://github.com/MLI-lab/DistributedFunSearch/commit/14dec8873064c8a8629ff1193ca89a4d5abe6f6b) · [历史集群脚本](https://github.com/MLI-lab/DistributedFunSearch/blob/0d0a7292a4e58f9eafe135f156ce7cf93c51f78d/analysis/baselines/hpc_scripts/run_gurobi_baseline.sh)
- 本次镜像含主分支和 PR 24 head，共 364 个可达提交、1,518 个不同的历史路径。检索相关文件名、选读候选文件，另查公开 release、tag、Actions 运行及其制品。找到的历史 `codebooks.json` 仅含单删除实例。检索未定位到该表项的历史 METIS、求解日志或八码字输出。[历史码本文件](https://github.com/MLI-lab/DistributedFunSearch/blob/841927556ee0dff40a31d348e0cee08a0fe04ef5/analysis/successful_functions/codebooks.json)
- ICLR 作者答辩列出当时加入的两个比较方法 OnlineMIS、ReduMIS。TMLR 作者在答辩中列出 Gurobi 作为 ILP 对照。另一条 TMLR 答辩记载了长度 8、双删除下优先函数得到的 7，以及在仅保留 VT₀(8) 码字的诱导子图上求得的精确值 5。这两项都没有提供全图上大小为 8 的码本。[ICLR 作者回复](https://openreview.net/forum?id=Tyqty7Wa8k&noteId=EXy09PQY8o) · [TMLR 对照方法回复](https://openreview.net/forum?id=qZ69Ozpo6v&noteId=pPVvGuMxoN) · [TMLR 子图实验回复](https://openreview.net/forum?id=qZ69Ozpo6v&noteId=Tb6lyCce4i)
- TMLR 最终投稿记录列出论文和 GitHub 代码链接，无单列的补件字段。ICLR 投稿记录列有标识 `adee150cb6271a3ef3b5592f8a3189a70d5b1216` 的 ZIP。访问该附件的哈希路径返回 404，正式 note ID 入口返回 403。ICLR 与 TMLR 的修订列表也均返回 403。附件内容、两个 ILP 数值首次出现的精确日期，以及历史运行怎样产生该表项，仍待确认。[ICLR 附件入口](https://openreview.net/attachment?id=Tyqty7Wa8k&name=supplementary_material)

论坛讨论另从固定第三方镜像按原始 note ID 对读。下表给出镜像原始 JSONL 中单条记录的字节位置和 SHA-256。字节区间从 0 起算，两端均包含，末尾包含换行。此处列的是快照内回复数。[镜像版本](https://huggingface.co/datasets/latkes/ai-research-index-iclr-openreview/tree/4c9e09931a7814d7500630ffd064b74f1c01bcf3/raw)

| 文件 | 投稿 ID | 回复数 | 字节区间 | 记录 SHA-256 |
|---|---|---:|---|---|
| `raw/iclr2026.jsonl` | `Tyqty7Wa8k` | 13 | 733989990–734036374 | `babbc1c986d29d170ff3cc1e5fb79f31cfc93850f92c8b8afe0ccefbac663789` |
| `raw/tmlr.jsonl` | `qZ69Ozpo6v` | 10 | 253661191–253696160 | `42a62fb76283b6435446182a15319c6f61ab1a4523e32ac0eac226046b9f0d16` |

来源获取和历史查询的实际命令、退出码及相应的响应摘要见 [retrieval.json](retrieval.json)。其中 `read_mirror.py` 是原审计的定位步骤。复查公开版可对相应 `mirror_url` 发起 `Range: bytes=起始-结束` 请求，确认 HTTP 206 后直接比较上述摘要。
