# BD-02 冻结字节托管回执

受检提交为 `be0c228d401782586a4a8e7d0cdd8599516af9e6`，本目录按作业保存 GitHub 返回的原始 ZIP。[运行 47250054852](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47250054852)

| 作业 | 原始工件 | ZIP SHA-256 |
| --- | --- | --- |
| [basis](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47250054852/job/144763189541) | [bd02-receipts-basis-1.zip](bd02-receipts-basis-1.zip) · [GitHub 工件 15800035190](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47250054852/artifacts/15800035190) | `209e8a598f696d8e8fc63fc73d5eb37d7011660935755f902b0b8920ae5e66e7` |
| [input · success](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47250054852/job/144764018991) | [bd02-receipts-input-1.zip](bd02-receipts-input-1.zip) · [GitHub 工件 15799575385](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47250054852/artifacts/15799575385) | `18b32ea4aacbbf940453be9e80948fb889016e906a48e79c2f6f7742c5b751d5` |

`identity.log` 记录检出 SHA。`commands.log` 记录基础 Lean 构建、通用重放测试、输入绑定和图输入模块编译均退出 0。`inputs.log` 记录 Lean 导出的 80,256 字节候选球和 75 字节树逐字节等于冻结 Git blob。`fixture.log` 保留通用重放健全性的类型、公理以及正负样例的实际输出。该工件覆盖基础作业，BD-02 的整树等式与最终定理分别由树作业和联合作业验收。


候选覆盖作业在同一 SHA 上编译了 4,096 个码字和 2,508 行候选的双向成员资格、严格行序及冻结文件解码定理。三项原始公理输出均为 `[propext, Classical.choice, Quot.sound]`。实际球流正控通过，截断、交换前两行和重复末行均遭拒绝，见 ZIP 内的 `input/reject-ball.log`。
